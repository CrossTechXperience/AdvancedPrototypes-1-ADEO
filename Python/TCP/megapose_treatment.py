import os
import json
import numpy as np
import cv2
from pathlib import Path
from typing import List, Dict
import tempfile

os.environ['MEGAPOSE_DATA_DIR'] = os.path.abspath("./local_data")
from megapose.config import LOCAL_DATA_DIR

try:
    from megapose.datasets.object_dataset import RigidObject, RigidObjectDataset
    from megapose.datasets.scene_dataset import CameraData, ObjectData
    from megapose.inference.types import ObservationTensor, PoseEstimatesType
    from megapose.inference.utils import make_detections_from_object_data
    from megapose.lib3d.transform import Transform
    from megapose.utils.load_model import NAMED_MODELS, load_named_model
    from ultralytics import YOLO
    from megapose.utils.logging import get_logger, set_logging_level
    print("MegaPose imported successfully")
except ImportError as e:
    print(f"MegaPose import error: {e}")
    print("Make sure MegaPose is properly installed")
    raise


logger = get_logger(__name__)


class MegaPoseTreatment:
    def __init__(self, model_name="megapose-1.0-RGB", enable_gui=False):
        """Initialize MegaPose treatment"""
        self.model_name = model_name
        self.enable_gui = enable_gui
        self.server_data = None
        
        # Model and object management
        self.object_dataset = None
        self.pose_estimator = None
        self.known_objects = {}
        self.dummy_object = None
        self.model_initialized = False
        
        # YOLO configuration
        self.yolo_dir = LOCAL_DATA_DIR / "yolo_model"
        self.yolo_model = YOLO(self.yolo_dir / "demo_v4.pt")
        self.yolo_threshold = 0.5
        
        # Load configuration files
        self._load_configurations()
        
        # VR camera calibration
        self.camera_K = np.array(self.camera_data['K'])
        self.dist_coeffs = np.array([-0.01431185, 0.00978014, 0.00409040, 0.00066129])
        set_logging_level("info")
    
    def _load_configurations(self):
        """Load YOLO and camera configuration files"""
        for filename, attr in [('labelTraduction.json', 'convert_label'), ('camera_data.json', 'camera_data')]:
            with open(self.yolo_dir / filename, 'r') as file:
                setattr(self, attr, json.load(file))
    
    def create_dummy_object(self):
        """Creates a dummy object to allow MegaPose initialization"""
        try:
            with tempfile.NamedTemporaryFile(mode='w', suffix='.ply', delete=False) as tmp:
                # Write PLY header and cube data
                header = "ply\nformat ascii 1.0\nelement vertex 8\nproperty float x\nproperty float y\nproperty float z\nelement face 12\nproperty list uchar int vertex_indices\nend_header\n"
                tmp.write(header)
                
                # Cube vertices and faces
                vertices = [[-10, -10, -10], [10, -10, -10], [10, 10, -10], [-10, 10, -10],
                           [-10, -10, 10], [10, -10, 10], [10, 10, 10], [-10, 10, 10]]
                faces = [[0, 1, 2], [0, 2, 3], [4, 7, 6], [4, 6, 5], [0, 4, 5], [0, 5, 1],
                        [2, 6, 7], [2, 7, 3], [0, 3, 7], [0, 7, 4], [1, 5, 6], [1, 6, 2]]
                
                for v in vertices:
                    tmp.write(f"{v[0]} {v[1]} {v[2]}\n")
                for f in faces:
                    tmp.write(f"3 {f[0]} {f[1]} {f[2]}\n")
                
                tmp_path = tmp.name
            
            dummy_obj = RigidObject(label="__dummy__", mesh_path=tmp_path, mesh_units="mm")
            logger.info("Dummy object created for initialization")
            return dummy_obj, tmp_path
            
        except Exception as e:
            logger.error(f"Error creating dummy object: {e}")
            raise
    
    def initialize_model(self):
        """Loads MegaPose model with at least one object"""
        try:
            # If no objects are loaded, create a dummy object
            self.load_known_objects()
            if not self.known_objects:
                logger.warning("No objects found, creating dummy object for initialization")
                dummy_obj, dummy_path = self.create_dummy_object()
                self.dummy_object = (dummy_obj, dummy_path)
                initial_objects = [dummy_obj]
            else:
                initial_objects = list(self.known_objects.values())
            
            # Create dataset with at least one object
            self.object_dataset = RigidObjectDataset(initial_objects)
            
            logger.info(f"Loading model {self.model_name} with {len(initial_objects)} object(s)")
            self.pose_estimator = load_named_model(self.model_name, self.object_dataset).cuda()
            
            self.model_initialized = True
            logger.info("MegaPose model loaded successfully")
            
        except Exception as e:
            logger.error(f"Error loading model: {e}")
            self._cleanup_dummy_object()
            raise
    
    def _cleanup_dummy_object(self):
        """Clean up dummy object file"""
        if self.dummy_object:
            try:
                os.unlink(self.dummy_object[1])
            except:
                pass
    
    def load_known_objects(self):
        """Loads known object meshes and reinitializes model if necessary"""
        mesh_dir = Path(LOCAL_DATA_DIR / "meshes")
        if not mesh_dir.exists():
            logger.warning(f"Meshes directory not found: {mesh_dir}")
            if not self.model_initialized:
                self.initialize_model()
            return
        
        rigid_objects = []
        for mesh_file in mesh_dir.glob("*.[po][lb][yj]"):
            try:
                label = mesh_file.stem
                rigid_obj = RigidObject(label=label, mesh_path=str(mesh_file), mesh_units="m")
                rigid_objects.append(rigid_obj)
                self.known_objects[label] = rigid_obj
                logger.info(f"Object loaded: {label} ({mesh_file.name})")
            except Exception as e:
                logger.error(f"Error loading {mesh_file}: {e}")
        
        if rigid_objects:
            self._cleanup_dummy_object()
            self.dummy_object = None
            self.object_dataset = RigidObjectDataset(rigid_objects)
        else:
            logger.warning("No objects found in meshes directory")
            if not self.model_initialized:
                self.initialize_model()
    
    def add_object_mesh(self, label: str, mesh_path: str, mesh_units: str = "mm"):
        """Dynamically adds a new object to the dataset"""
        if not os.path.exists(mesh_path):
            return
        
        self.known_objects[label] = RigidObject(label=label, mesh_path=mesh_path, mesh_units=mesh_units)
        
        if self.dummy_object and len(self.known_objects) == 1:
            self._cleanup_dummy_object()
            self.dummy_object = None
        
        self.object_dataset = RigidObjectDataset(list(self.known_objects.values()))
        self.pose_estimator = load_named_model(self.model_name, self.object_dataset).cuda()
        logger.info(f"New object added: {label}")
    
    def process_frame_with_megapose(self, frame_data: Dict):
        """Processes a frame with MegaPose and returns 6DOF poses"""
        try:
            # Ensure model is initialized
            if not self.model_initialized:
                self.initialize_model()
            
            # If we still only have dummy object, try loading real objects
            if self.dummy_object and len(self.known_objects) == 0:
                self.load_known_objects()
            
            # Extract data
            metadata = frame_data['metadata']
            image_data = frame_data['image_data']
            
            camera_data = metadata.get('cameraData', {})            
            passthrough_pos,passthrough_rot,K_matrix = self.extract_camera_data(camera_data)

            # Convert image
            nparr = np.frombuffer(image_data, np.uint8)
            img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            img_rgb = img
            
            # Skip bounding boxes from Unity, use YOLO instead
            height, width = img_rgb.shape[:2]
            camera_data = self.create_camera_data(width, height)
            
            logger.info(f"K matrix: {K_matrix}")
            # Create observation tensor
            observation = ObservationTensor.from_numpy(img_rgb, None, self.camera_K).cuda()

            # Run YOLO detection
            results = self.yolo_model(img_rgb)
            object_data_list = self.run_yolo(yolo_output=results,img=img)
            
            if self.enable_gui:
                cv2.imshow("YOLO Detection", img)
                cv2.waitKey(1)
            
            if not object_data_list:
                logger.warning("No known objects detected")
                return None, metadata.get('frame_number', 0)
            
            # Create MegaPose detections
            detections = make_detections_from_object_data(object_data_list).cuda()
            
            # Execute MegaPose inference
            logger.info(f"Running MegaPose on {len(object_data_list)} objects")
            model_info = NAMED_MODELS[self.model_name]
            output, _ = self.pose_estimator.run_inference_pipeline(
                observation, 
                detections=detections,
                **model_info["inference_parameters"]
            )
            
            # Convert results to Unity format
            poses_6dof = self.convert_megapose_to_unity(output, metadata, img_rgb)
            return poses_6dof, metadata.get('frame_number', 0)
            
        except Exception as e:
            logger.error(f"Error in process_frame_with_megapose: {e}")
            import traceback
            traceback.print_exc()
            return None, 0
    
    def create_camera_data(self, width: int, height: int) -> CameraData:
        """Creates camera data for MegaPose"""
        return CameraData(
            K=self.camera_K,
            resolution=(height, width),
            TWC=Transform((0,0,0,1),(0,0,0))
        )
        
    def extract_camera_data(self, camera_data):
	    """Extracts camera data for MegaPose"""
	    # Position 
	    passthrough_pos = camera_data.get('passthroughPosition', {})
	    vr_position = [
        	passthrough_pos.get('x', 0),
        	passthrough_pos.get('y', 0),
        	passthrough_pos.get('z', 0)
	    ]
	    # Rotation (quaternion)
	    passthrough_rot = camera_data.get('passthroughRotation', {})
	    vr_rotation = [
        	passthrough_rot.get('x', 0),
        	passthrough_rot.get('y', 0),
        	passthrough_rot.get('z', 0),
        	passthrough_rot.get('w', 1)
	    ]
	    # Matrice intrinsèque
	    intrinsic_flat = camera_data.get('intrinsicMatrix', [])
	    if len(intrinsic_flat) == 9:
	        K_matrix = np.array(intrinsic_flat).reshape(3, 3)
	    else:
	        K_matrix = None
	
	    return vr_position, vr_rotation,K_matrix
    
    def run_yolo(self, yolo_output, img):
        # Prepare detections (filter dummy object)
        object_data_list = []

        for result in yolo_output:
            boxes = result.boxes  # Contains detected boxes
            for box in boxes:
                # Bbox coordinates (x1, y1, x2, y2)
                x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                conf = box.conf[0].item()
                cls = int(box.cls[0].item())
                
                if conf < self.yolo_threshold:
                    continue
                    
                # Convert YOLO class to mesh label
                yolo_class_name = self.yolo_model.names[cls]
                if yolo_class_name in self.convert_label:
                    label = self.convert_label[yolo_class_name]
                else:
                    label = "Screwdriver_Metabo"  # Fallback
                
                if label not in self.known_objects or label == "__dummy__":
                    logger.warning(f"Mesh not found for object: {label}")
                    continue
                
                # Create ObjectData with bbox
                obj_data = ObjectData(
                    label=label,
                    bbox_modal=[x1, y1, x2, y2]
                )
                object_data_list.append(obj_data)
                
                if self.enable_gui:
                    # Draw box on image
                    cv2.rectangle(img, (int(x1), int(y1)), (int(x2), int(y2)), (0, 255, 0), 2)
                    cv2.putText(img, f"{label} {conf:.2f}", (int(x1), int(y1) - 10),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        return object_data_list
    
    def convert_megapose_to_unity(self, pose_estimates: PoseEstimatesType, metadata: Dict, img: np.ndarray) -> List[Dict]:
        """Converts MegaPose results to Unity format"""
        poses_6dof = []
        
        labels = pose_estimates.infos["label"]
        poses = pose_estimates.poses.cpu().numpy()
        
        # Extract VR camera transform data
        camera_data = metadata.get('cameraData', {})
        passthrough_pos = camera_data.get('passthroughPosition', {})
        vr_position = np.array([
            passthrough_pos.get('x', 0),
            passthrough_pos.get('y', 0),
            passthrough_pos.get('z', 0)
        ])
        
        # Rotation (quaternion)
        passthrough_rot = camera_data.get('passthroughRotation', {})
        vr_rotation = np.array([
            passthrough_rot.get('x', 0),
            passthrough_rot.get('y', 0),
            passthrough_rot.get('z', 0),
            passthrough_rot.get('w', 1)
        ])

        from scipy.spatial.transform import Rotation
        cam_rot = Rotation.from_quat(vr_rotation)  # x,y,z,w format
        camera_matrix = np.eye(4)
        camera_matrix[:3, :3] = cam_rot.as_matrix()
        camera_matrix[:3, 3] = vr_position

        for i, (label, pose) in enumerate(zip(labels, poses)):
            # Coordinate system transformations
            # Convert right-handed object to left-handed coordinate system
            transform_x = np.array([[-1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]])
            transform_y = np.array([[1,0,0,0],[0,-1,0,0],[0,0,1,0],[0,0,0,1]])

            pose = transform_y @ pose @ transform_x
            logger.info(f"Left-handed pose: {pose}")

            # Transform to world coordinates
            world_pose = camera_matrix @ pose
            
            rotation_matrix = world_pose[:3, :3]
            translation = world_pose[:3, 3]

            # Convert rotation matrix to quaternion
            rot = Rotation.from_matrix(rotation_matrix)
            quaternion = rot.as_quat()  # [x, y, z, w]
            
            # Translation is already in meters based on the model
            translation_m = translation
            
            # Adjust for Unity coordinate system
            unity_rotation = {
                "x": float(quaternion[0]),
                "y": float(quaternion[1]),
                "z": float(quaternion[2]),
                "w": float(quaternion[3])
            }
            
            unity_position = {
                "x": float(translation_m[0]),
                "y": float(translation_m[1]),
                "z": float(translation_m[2])
            }
            logger.info(f"6DOF pose for {label}: pos={unity_position}, rot={unity_rotation}")
            
            pose_6dof = {
                "label": label,
                "position": unity_position,
                "rotation": unity_rotation,
                "confidence": 0.9,  # MegaPose doesn't provide direct confidence score
                "pose_matrix": pose.tolist()  # Complete matrix for debug
            }
            
            poses_6dof.append(pose_6dof)
        
        return poses_6dof
    
    def __del__(self):
        """Clean up dummy object on destruction"""
        self._cleanup_dummy_object()

if __name__ == "__main__":
    treatment = MegaPoseTreatment(
        model_name='megapose-1.0-RGB-multi-hypothesis',
        enable_gui=True
    )
    treatment.initialize_model()
