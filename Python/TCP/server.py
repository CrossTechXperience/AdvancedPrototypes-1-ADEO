import socket
import struct
import threading
import cv2
import numpy as np
import json
import time
from threading import Lock
import os
from datetime import datetime

class Server:
    def __init__(self, host='0.0.0.0', port=8888, treatment=None, save_images=True, save_directory="received_images"):
        self.unity_clients = []
        self.client_lock = Lock()
        self.host = host
        self.port = port
        self.socket = None
        self.running = False
        self.treatment = treatment
        self.enable_gui = False
        
        # Image saving configuration
        self.save_images = save_images
        self.save_directory = save_directory
        self.frame_counter = 0
        self.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if self.save_images:
            self.setup_save_directory()
        
        if self.treatment:
            self.treatment.server_data = self
            if hasattr(self.treatment, 'enable_gui'):
                self.enable_gui = self.treatment.enable_gui
    
    def setup_save_directory(self):
        """Creates directory structure for saving images"""
        self.session_directory = os.path.join(self.save_directory, f"session_{self.session_id}")
        self.images_directory = os.path.join(self.session_directory, "images")
        self.metadata_directory = os.path.join(self.session_directory, "metadata")
        
        for dir_path in [self.images_directory, self.metadata_directory]:
            os.makedirs(dir_path, exist_ok=True)
        
        print(f"Save directory created: {self.session_directory}")
    
    def save_frame_data(self, frame_data):
        """Saves received image and metadata"""
        if not self.save_images:
            return
        
        try:
            self.frame_counter += 1
            metadata = frame_data['metadata']
            timestamp = metadata.get('timestamp', int(time.time() * 1000))
            frame_number = metadata.get('frame_number', self.frame_counter)
            base_filename = f"frame_{frame_number:06d}_{timestamp}"
            
            # Save files
            filenames = [
                (os.path.join(self.images_directory, f"{base_filename}.jpg"), frame_data['image_data'], 'wb'),
                (os.path.join(self.metadata_directory, f"{base_filename}.json"), json.dumps(metadata, indent=2), 'w')
            ]
            
            for filename, data, mode in filenames:
                with open(filename, mode) as f:
                    f.write(data)
            
            if self.frame_counter % 10 == 0:
                print(f"Saved: Frame {frame_number}")
            
            return filenames[0][0], filenames[1][0]
            
        except Exception as e:
            print(f"Error during save: {e}")
            return None, None
    
    def start_server(self):
        """Starts the TCP server"""
        try:
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.socket.bind((self.host, self.port))
            self.socket.listen(1)
            
            print(f"VR 3D Server started on {self.host}:{self.port}")
            if self.save_images:
                print(f"Image saving enabled in: {self.session_directory}")
            print("Waiting for Unity connection...")
            
            while True:
                client_socket, client_address = self.socket.accept()
                print(f"Unity connection established with {client_address}")
                
                client_thread = threading.Thread(target=self.handle_client, args=(client_socket,))
                client_thread.daemon = True
                client_thread.start()
                
        except Exception as e:
            print(f"Server error: {e}")
        finally:
            self.stop_server()
    
    def handle_client(self, client_socket):
        """Handles a connected Unity client"""
        self.running = True
        
        with self.client_lock:
            self.unity_clients.append(client_socket)
        
        try:
            while self.running:
                frame_data = self.receive_frame_with_data(client_socket)
                if frame_data:
                    if self.save_images:
                        self.save_frame_data(frame_data)
                    
                    if self.treatment:
                        poses_6dof, frame_number = self.treatment.process_frame_with_megapose(frame_data)
                        if poses_6dof is not None:
                            self.send_poses_to_unity(poses_6dof, frame_number, client_socket)
                        else:
                            self.send_empty_response(frame_number, client_socket)
                    else:
                        self.process_frame_basic(frame_data, client_socket)
                else:
                    break
        except Exception as e:
            print(f"Client error: {e}")
        finally:
            with self.client_lock:
                if client_socket in self.unity_clients:
                    self.unity_clients.remove(client_socket)
            client_socket.close()
            print("Unity connection closed")
            
            if self.save_images and self.frame_counter > 0:
                print(f"\nSession summary:")
                print(f" - Total frames received: {self.frame_counter}")
                print(f" - Images saved in: {self.images_directory}")
                print(f" - Metadata saved in: {self.metadata_directory}")
    
    def process_frame_basic(self, frame_data, client_socket):
        """Basic frame processing (without pose estimation)"""
        try:
            metadata = frame_data['metadata']
            camera_data = metadata.get('cameraData', {})
            bounding_boxes = metadata.get('boundingBoxes', [])
            pos = camera_data.get('position', {})
            
            print(f"Frame received - Size: {len(frame_data['image_data'])} bytes")
            print(f" - Camera position: ({pos.get('x', 0):.2f}, {pos.get('y', 0):.2f}, {pos.get('z', 0):.2f})")
            print(f" - Objects detected: {len(bounding_boxes)}")
            
            if self.enable_gui:
                self.display_frame_with_boxes(frame_data)
            
            self.send_confirmation_to_unity({
                "status": "received",
                "frame_number": metadata.get('frame_number', self.frame_counter),
                "timestamp": time.time(),
                "objects_detected": len(bounding_boxes)
            }, client_socket)
            
        except Exception as e:
            print(f"Basic processing error: {e}")
    
    def display_frame_with_boxes(self, frame_data):
        """Displays image with bounding boxes if GUI enabled"""
        try:
            img = cv2.imdecode(np.frombuffer(frame_data['image_data'], np.uint8), cv2.IMREAD_COLOR)
            height, width = img.shape[:2]
            
            for bbox in frame_data['metadata'].get('boundingBoxes', []):
                x1, y1, x2, y2 = [int(bbox[k] * (width if 'x' in k else height)) for k in ['x1', 'y1', 'x2', 'y2']]
                conf = bbox.get('confidence', 0.5)
                color = (0, int(255 * conf), int(255 * (1 - conf)))
                
                cv2.rectangle(img, (x1, y1), (x2, y2), color, 2)
                cv2.putText(img, f"{bbox.get('className', 'Unknown')} ({conf:.2f})", 
                           (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)
            
            cv2.imshow('Unity VR Stream', img)
            cv2.waitKey(1)
            
        except Exception as e:
            print(f"GUI display error: {e}")
    
    def send_confirmation_to_unity(self, data, client):
        """Sends reception confirmation to Unity"""
        try:
            json_bytes = json.dumps(data, separators=(',', ':')).encode('utf-8')
            client.send(struct.pack('i', len(json_bytes)) + json_bytes)
        except Exception as e:
            print(f"Confirmation send error: {e}")
    
    def send_poses_to_unity(self, poses_6dof, frame_number, client_socket):
        """Sends 6DOF poses to Unity"""
        try:
            response_data = {
                "frame_number": frame_number,
                "timestamp": time.time(),
                "poses_6dof": poses_6dof,
                "status": "success"
            }
            
            json_bytes = json.dumps(response_data, separators=(',', ':')).encode('utf-8')
            client_socket.send(struct.pack('i', len(json_bytes)) + json_bytes)
            print(f"6DOF poses sent to Unity: {len(poses_6dof)} objects")
            
        except Exception as e:
            print(f"Error sending poses to Unity: {e}")
    
    def send_empty_response(self, frame_number, client_socket):
        """Sends empty response to Unity"""
        try:
            response_data = {
                "frame_number": frame_number,
                "timestamp": time.time(),
                "poses_6dof": [],
                "status": "no_objects"
            }
            
            json_bytes = json.dumps(response_data, separators=(',', ':')).encode('utf-8')
            client_socket.send(struct.pack('i', len(json_bytes)) + json_bytes)
        except Exception as e:
            print(f"Error sending empty response: {e}")
    
    def receive_frame_with_data(self, client_socket):
        """Receives frame with metadata"""
        try:
            # Header size
            header_size_data = self.receive_exact(client_socket, 4)
            if not header_size_data:
                return None
            header_size = struct.unpack('i', header_size_data)[0]
            
            # JSON header
            header_data = self.receive_exact(client_socket, header_size)
            if not header_data:
                return None
            metadata = json.loads(header_data.decode('utf-8'))
            
            # Image size
            image_size_data = self.receive_exact(client_socket, 4)
            if not image_size_data:
                return None
            image_size = struct.unpack('i', image_size_data)[0]
            
            # Image data
            image_data = self.receive_exact(client_socket, image_size)
            if not image_data:
                return None
            
            return {'metadata': metadata, 'image_data': image_data}
        except Exception as e:
            print(f"Reception error: {e}")
            return None
    
    def receive_exact(self, client_socket, num_bytes):
        """Receives exactly num_bytes"""
        data = b''
        while len(data) < num_bytes:
            chunk = client_socket.recv(num_bytes - len(data))
            if not chunk:
                return None
            data += chunk
        return data
    
    def stop_server(self):
        """Stops the server"""
        self.running = False
        
        if self.socket:
            try:
                self.socket.close()
            except:
                pass
        
        if self.enable_gui:
            cv2.destroyAllWindows()
        
        if self.save_images and self.frame_counter > 0:
            print(f"\n=== Final session summary ===")
            print(f"Session ID: {self.session_id}")
            print(f"Total frames processed: {self.frame_counter}")
            print(f"Data saved in: {self.session_directory}")
        
        print("Server stopped")
    
    def get_session_info(self):
        """Returns information about the current session"""
        return {
            "session_id": self.session_id,
            "frames_received": self.frame_counter,
            "save_directory": self.session_directory if self.save_images else None,
            "save_enabled": self.save_images
        }