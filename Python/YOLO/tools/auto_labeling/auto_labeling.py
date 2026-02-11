import os
import cv2
import shutil
from tqdm import tqdm
from ultralytics import YOLO


def print_usage():
    """Print usage instructions for the YOLO Auto-Labeling Tool"""
    print("=" * 60)
    print(" YOLO AUTO-LABELING TOOL")
    print("=" * 60)
    print("\nOptimized for: Automatic annotation generation using pre-trained YOLO models")
    print("Environment: Uses teacher model to generate annotations for new images")
    print("\nUSAGE:")
    print("  python auto_labeling.py")
    print("\nCONFIGURATION:")
    print("  • Input:  'images' folder (place images to label)")
    print("  • Model:  'teacher_model.pt' (pre-trained YOLO model)")
    print("  • Output: 'results/annotations' folder (YOLO format .txt files)")
    print("  • Debug:  'results/visualizations' folder (annotated images)")
    print("\nCUSTOM USAGE:")
    print("  from auto_labeling import YoloAutoLabeler")
    print("  labeler = YoloAutoLabeler('teacher_model.pt', 'images', confidence=0.9)")
    print("  results = labeler.run()")
    print("\nFEATURES:")
    print("  ✓ Batch processing of images")
    print("  ✓ Configurable confidence threshold")
    print("  ✓ Debug visualizations")
    print("  ✓ YOLO format annotation output")
    print("=" * 60)


class YoloAutoLabeler:
    """Automatic YOLO annotation generation using pre-trained models"""
    
    def __init__(self, model_path="teacher_model.pt", input_folder="images", 
                 output_folder="results/annotations", viz_folder="results/visualizations",failed_folder="results/failed", 
                 confidence=0.9, enable_visualization=True):
        self.model_path = model_path
        self.input_folder = input_folder
        self.output_folder = output_folder
        self.viz_folder = viz_folder
        self.failed_folder = failed_folder
        self.confidence = confidence
        self.enable_visualization = enable_visualization
        self.model = None
        
    def load_model(self):
        """Load YOLO model from file."""
        if not os.path.exists(self.model_path):
            raise FileNotFoundError(f"Model file not found: {self.model_path}")
        
        print(f"Loading model from {self.model_path}...")
        self.model = YOLO(self.model_path)
        print("✓ Model loaded successfully")
        
    def get_image_files(self):
        """Get list of image files from input folder."""
        if not os.path.exists(self.input_folder):
            raise FileNotFoundError(f"Input folder not found: {self.input_folder}")
            
        image_extensions = ['.jpg', '.jpeg', '.png', '.bmp']
        image_files = [f for f in os.listdir(self.input_folder) 
                      if os.path.splitext(f.lower())[1] in image_extensions]
        return image_files
        
    def process_single_image(self, img_file):
        """Process a single image and generate annotations."""
        img_path = os.path.join(self.input_folder, img_file)
        base_name = os.path.splitext(img_file)[0]
        
        # Read image for dimensions
        img = cv2.imread(img_path)
        if img is None:
            print(f"Warning: Could not read image {img_file}")
            # Move failed image to failed folder
            failed_img_path = os.path.join(self.failed_folder, img_file)
            shutil.move(img_path, failed_img_path)
            return False
            
        height, width = img.shape[:2]
        
        # Run detection
        results = self.model(img_path, conf=self.confidence)
        
        # Create annotation file
        label_file = os.path.join(self.output_folder, f"{base_name}.txt")
        annotations_count = 0
        
        with open(label_file, 'w') as f:
            for result in results:
                if result.boxes is not None:
                    for box in result.boxes:
                        # Get detection data
                        xyxy = box.xyxy[0].cpu().numpy()
                        x1, y1, x2, y2 = xyxy
                        class_id = int(box.cls[0].item())
                        
                        # Convert to YOLO format (normalized)
                        x_center = ((x1 + x2) / 2) / width
                        y_center = ((y1 + y2) / 2) / height
                        bbox_width = (x2 - x1) / width
                        bbox_height = (y2 - y1) / height
                        
                        # Write annotation
                        f.write(f"{class_id} {x_center:.6f} {y_center:.6f} {bbox_width:.6f} {bbox_height:.6f}\n")
                        annotations_count += 1

        # Check if annotation file is empty or no detections found
        if annotations_count == 0:
            # Remove empty annotation file
            if os.path.exists(label_file):
                os.remove(label_file)
            # Move image to failed folder
            failed_img_path = os.path.join(self.failed_folder, img_file)
            shutil.move(img_path, failed_img_path)
            return False
        
        # Create visualization for debugging if enabled
        if self.enable_visualization:
            for result in results:
                annotated_img = result.plot()
                annotated_img_bgr = cv2.cvtColor(annotated_img, cv2.COLOR_RGB2BGR)
                viz_path = os.path.join(self.viz_folder, f"debug_{img_file}")
                cv2.imwrite(viz_path, annotated_img_bgr)
        
        return True, annotations_count
        
    def run(self):
        """Execute complete auto-labeling process"""
        print("🤖 YOLO Auto-Labeling")
        
        # Setup directories
        os.makedirs(self.output_folder, exist_ok=True)
        os.makedirs(self.failed_folder, exist_ok=True)
        if self.enable_visualization:
            os.makedirs(self.viz_folder, exist_ok=True)
        
        # Load model
        try:
            self.load_model()
        except FileNotFoundError as e:
            print(f" {e}")
            return None
        
        # Get image files
        try:
            image_files = self.get_image_files()
        except FileNotFoundError as e:
            print(f" {e}")
            return None
            
        if not image_files:
            print(f" No image files found in {self.input_folder}")
            return None
        
        print(f" Found {len(image_files)} images in {self.input_folder}")
        print(f" Confidence threshold: {self.confidence}")
        
        # Process images
        successful_count = 0
        total_annotations = 0
        failed_images = []
        
        for img_file in tqdm(image_files, desc=" Processing"):
            try:
                success, annotations = self.process_single_image(img_file)
                if success:
                    successful_count += 1
                    total_annotations += annotations
                else:
                    failed_images.append(img_file)
            except Exception as e:
                print(f"Error processing {img_file}: {e}")
                failed_images.append(img_file)
        
        # Results
        print(f"\n AUTO-LABELING COMPLETE")
        print(f"   Processed: {successful_count}/{len(image_files)} images")
        print(f"   Generated: {total_annotations} annotations")
        print(f"    Annotations: {self.output_folder}")
        print(f"    Failed: {self.failed_folder}")
        if self.enable_visualization:
            print(f"     Visualizations: {self.viz_folder}")
        
        if failed_images:
            print(f"     Failed: {len(failed_images)} images")
            for img in failed_images:
                print(f"      • {img}")
        
        return {
            'processed_images': successful_count,
            'total_images': len(image_files),
            'total_annotations': total_annotations,
            'failed_images': failed_images,
            'output_directory': self.output_folder,
            'visualization_directory': self.viz_folder if self.enable_visualization else None
        }

def main():
    """Main execution function"""
    print_usage()
    labeler = YoloAutoLabeler()
    return labeler.run()


if __name__ == "__main__":
    main()