import albumentations as A
import cv2
import os
from tqdm import tqdm
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np


def print_usage():
    """Print usage instructions for the YOLO Data Augmentation Tool"""
    print("=" * 60)
    print("YOLO DATA AUGMENTATION TOOL - RETAIL/TOOLS DETECTION")
    print("=" * 60)
    print("\nOptimized for: Tools, Kitchen Equipment, Brand Detection in Retail")
    print("Environment: Sales departments (Leroy Merlin, retail stores)")
    print("\nUSAGE:")
    print("  python albumentation_process.py")
    print("\nCONFIGURATION:")
    print("  • Input:  'data' folder (scans all subfolders)")
    print("  • Output: 'results/albumentation_results' folder")
    print("  • Visualizations: 'results/visualizations' folder")
    print("  • Format: YOLO format (images + .txt annotations)")
    print("\nCUSTOM USAGE:")
    print("  from albumentation_process import YoloDataAugmenter")
    print("  augmenter = YoloDataAugmenter('my_data', 'my_results', aug_count=5)")
    print("  results = augmenter.run()")
    print("\nTRANSFORMATIONS:")
    print("  ✓ Retail lighting simulation (LED/fluorescent)")
    print("  ✓ Customer viewing angles (realistic rotations)")
    print("  ✓ Brand-preserving color adjustments")
    print("  ✓ Distance/scale variations")
    print("  ✓ Real-world noise and blur effects")
    print("=" * 60)


class YoloDataAugmenter:
    """Augment YOLO datasets for retail tool/brand detection while preserving object identity"""
    
    def __init__(self, data_dir="data", output_dir="results/albumentation_results", augmentations_per_image=3, enable_visualization=True):
        self.data_dir = data_dir
        self.output_dir = output_dir
        self.visualization_dir = "results/visualizations"
        self.augmentations_per_image = augmentations_per_image
        self.enable_visualization = enable_visualization
        self.class_names = self._find_classes()

    def _find_classes(self):
        """Find class names recursively"""
        for root, _, files in os.walk(self.data_dir):
            for class_file in ["classes.txt", "obj.names", "coco.names"]:
                if class_file in files:
                    with open(os.path.join(root, class_file), 'r') as f:
                        classes = {i: line.strip() for i, line in enumerate(f) if line.strip()}
                    print(f"Found {len(classes)} classes in {class_file}")
                    return classes
        return {0: 'Object_0'}

    def _collect_pairs(self):
        """Collect image-annotation pairs recursively"""
        pairs = []
        for root, _, files in os.walk(self.data_dir):
            for file in files:
                if file.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp')):
                    img_path = os.path.join(root, file)
                    txt_path = os.path.splitext(img_path)[0] + '.txt'
                    if os.path.exists(txt_path):
                        pairs.append((img_path, txt_path))
        return pairs

    def _read_annotations(self, txt_path):
        """Read YOLO annotations"""
        with open(txt_path, 'r') as f:
            annotations = []
            for line in f:
                if line.strip():
                    parts = line.strip().split()
                    class_id = int(float(parts[0]))
                    bbox = list(map(float, parts[1:5]))
                    annotations.append((bbox, class_id))
        return annotations

    def _convert_bbox(self, bbox, img_w, img_h, to_coco=True):
        """Convert between YOLO and COCO bbox formats"""
        if to_coco:  # YOLO to COCO
            cx, cy, w, h = bbox
            x_min = (cx - w/2) * img_w
            y_min = (cy - h/2) * img_h
            return [x_min, y_min, w * img_w, h * img_h]
        else:  # COCO to YOLO
            x_min, y_min, w, h = bbox
            cx = (x_min + w/2) / img_w
            cy = (y_min + h/2) / img_h
            return [cx, cy, w/img_w, h/img_h]

    def _draw_bbox(self, image, bbox, class_id, color=(0, 255, 0), thickness=2):
        """Draw bounding box on image with class label"""
        h, w = image.shape[:2]
        cx, cy, bw, bh = bbox
        
        # Convert YOLO to pixel coordinates
        x_min = int((cx - bw/2) * w)
        y_min = int((cy - bh/2) * h)
        x_max = int((cx + bw/2) * w)
        y_max = int((cy + bh/2) * h)
        
        # Draw rectangle
        cv2.rectangle(image, (x_min, y_min), (x_max, y_max), color, thickness)
        
        # Draw label
        class_name = self.class_names.get(class_id, f"Class_{class_id}")
        label = f"{class_name} ({class_id})"
        
        # Get text size for background rectangle
        (text_w, text_h), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1)
        
        # Draw label background
        cv2.rectangle(image, (x_min, y_min - text_h - 5), (x_min + text_w, y_min), color, -1)
        
        # Draw text
        cv2.putText(image, label, (x_min, y_min - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        return image

    def _create_visualization(self, original_img, original_bboxes, original_classes, 
                            augmented_img, augmented_bboxes, augmented_classes, base_name, aug_idx):
        """Create side-by-side comparison visualization"""
        # Create copies for drawing
        orig_vis = original_img.copy()
        aug_vis = augmented_img.copy()
        
        # Draw bounding boxes on original
        for bbox, class_id in zip(original_bboxes, original_classes):
            orig_vis = self._draw_bbox(orig_vis, bbox, class_id, (0, 255, 0))
        
        # Draw bounding boxes on augmented (different color)
        for bbox, class_id in zip(augmented_bboxes, augmented_classes):
            aug_vis = self._draw_bbox(aug_vis, bbox, class_id, (255, 165, 0))
        
        # Create side-by-side comparison
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 7))
        
        ax1.imshow(cv2.cvtColor(orig_vis, cv2.COLOR_BGR2RGB))
        ax1.set_title(f"Original: {base_name}", fontsize=12, fontweight='bold')
        ax1.axis('off')
        
        ax2.imshow(cv2.cvtColor(aug_vis, cv2.COLOR_BGR2RGB))
        ax2.set_title(f"Augmented #{aug_idx}", fontsize=12, fontweight='bold')
        ax2.axis('off')
        
        plt.tight_layout()
        
        # Save visualization
        vis_path = os.path.join(self.visualization_dir, f"{base_name}_comparison_{aug_idx}.jpg")
        plt.savefig(vis_path, dpi=150, bbox_inches='tight')
        plt.close()
        
        return vis_path

    def _create_retail_pipeline(self):
        """Create augmentation pipeline optimized for retail tool/brand detection"""
        return A.Compose([
            # RETAIL LIGHTING CONDITIONS
            # Simulate LED/fluorescent lighting variations common in stores
            A.RandomBrightnessContrast(
                brightness_limit=0.15,  # Conservative: preserve brand visibility
                contrast_limit=0.15,    # Maintain logo readability
                p=0.8
            ),
            
            # CUSTOMER VIEWING ANGLES
            # Realistic rotations as customers view products on shelves
            A.Rotate(limit=8, p=0.6),  # Small rotations: products mostly upright
            A.ShiftScaleRotate(
                shift_limit=0.08,      # Slight position shifts
                scale_limit=0.15,      # Distance variations
                rotate_limit=5,        # Minimal additional rotation
                p=0.5
            ),
            
            # PERSPECTIVE CORRECTIONS
            # Horizontal flip for left/right shelf positions
            A.HorizontalFlip(p=0.4),  # Lower probability: tools have specific orientations
            
            # RETAIL COLOR CONDITIONS
            # Conservative color adjustments to preserve brand colors
            A.HueSaturationValue(
                hue_shift_limit=8,     # Minimal hue change: keep brand colors
                sat_shift_limit=15,    # Slight saturation: maintain brand vibrancy
                val_shift_limit=10,    # Small value changes
                p=0.4
            ),
            
            # LIGHTING TEMPERATURE SIMULATION
            # Simulate warm/cool retail lighting
            A.RGBShift(
                r_shift_limit=10,      # Subtle color temperature shifts
                g_shift_limit=10,
                b_shift_limit=10,
                p=0.3
            ),
            
            # REAL-WORLD CONDITIONS
            # Light noise: simulate camera sensors
            A.GaussNoise(var_limit=(5.0, 15.0), p=0.25),
            
            # Slight blur: simulate focus/motion
            A.Blur(blur_limit=2, p=0.15),
            
            # RETAIL ENVIRONMENT EFFECTS
            # Shadows from shelf lighting
            A.RandomShadow(
                shadow_roi=(0, 0, 1, 1),
                num_shadows_lower=1,
                num_shadows_upper=1,
                p=0.2
            ),
            
            # Enhanced local contrast (CLAHE) for better feature visibility
            A.CLAHE(clip_limit=1.5, tile_grid_size=(4, 4), p=0.2),
            
        ], bbox_params=A.BboxParams(
            format='coco',
            label_fields=['class_ids'],
            min_visibility=0.4,  # Higher threshold: ensure object remains visible
            min_area=80          # Minimum area for detection
        ))

    def _augment_pair(self, img_path, txt_path):
        """Augment single image-annotation pair"""
        # Load and prepare image
        image = cv2.imread(img_path)
        if image is None:
            return 0
        original_img_bgr = image.copy()  # Keep original for visualization
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        h, w = image.shape[:2]

        # Read annotations
        annotations = self._read_annotations(txt_path)
        if not annotations:
            return 0

        # Extract original bboxes and class_ids for visualization
        original_bboxes = [bbox for bbox, _ in annotations]
        original_class_ids = [class_id for _, class_id in annotations]

        # Convert to COCO format
        coco_bboxes = [self._convert_bbox(bbox, w, h, True) for bbox, _ in annotations]
        class_ids = [class_id for _, class_id in annotations]

        # Create pipeline
        transform = self._create_retail_pipeline()
        base_name = Path(img_path).stem
        successful = 0

        # Generate augmentations
        for i in range(self.augmentations_per_image * 2):
            try:
                augmented = transform(image=image, bboxes=coco_bboxes, class_ids=class_ids)
                if not augmented['bboxes']:
                    continue

                # Save augmented image
                aug_img = augmented['image']
                aug_h, aug_w = aug_img.shape[:2]
                
                img_out = os.path.join(self.output_dir, f"{base_name}_aug_{successful}.jpg")
                cv2.imwrite(img_out, cv2.cvtColor(aug_img, cv2.COLOR_RGB2BGR))

                # Convert augmented bboxes back to YOLO format and save annotations
                yolo_bboxes_aug = []
                txt_out = os.path.join(self.output_dir, f"{base_name}_aug_{successful}.txt")
                with open(txt_out, 'w') as f:
                    for bbox, class_id in zip(augmented['bboxes'], augmented['class_ids']):
                        yolo_bbox = self._convert_bbox(bbox, aug_w, aug_h, False)
                        yolo_bboxes_aug.append(yolo_bbox)
                        f.write(f"{int(class_id)} {' '.join(f'{x:.6f}' for x in yolo_bbox)}\n")

                # Create visualization if enabled
                if self.enable_visualization:
                    self._create_visualization(
                        original_img_bgr, original_bboxes, original_class_ids,
                        cv2.cvtColor(aug_img, cv2.COLOR_RGB2BGR), yolo_bboxes_aug, 
                        augmented['class_ids'], base_name, successful
                    )

                successful += 1
                if successful >= self.augmentations_per_image:
                    break

            except Exception as e:
                print(f"Error augmenting {img_path}: {e}")
                continue

        return successful

    def run(self):
        """Execute complete augmentation process"""
        print(" YOLO Retail Tool/Brand Augmentation")
        
        # Setup directories
        os.makedirs(self.output_dir, exist_ok=True)
        if self.enable_visualization:
            os.makedirs(self.visualization_dir, exist_ok=True)
        
        pairs = self._collect_pairs()
        
        if not pairs:
            print(f" No image-annotation pairs found in {self.data_dir}")
            return None

        print(f" Found {len(pairs)} image pairs in {self.data_dir}")
        print(f" Classes: {list(self.class_names.values())}")
        
        # Process pairs
        total_aug = 0
        success_pairs = 0
        
        for img_path, txt_path in tqdm(pairs, desc="🔄 Augmenting"):
            augs = self._augment_pair(img_path, txt_path)
            if augs > 0:
                success_pairs += 1
                total_aug += augs

        # Copy class files
        for class_file in ["classes.txt", "obj.names", "coco.names"]:
            for root, _, files in os.walk(self.data_dir):
                if class_file in files:
                    src = os.path.join(root, class_file)
                    dst = os.path.join(self.output_dir, class_file)
                    with open(src, 'r') as s, open(dst, 'w') as d:
                        d.write(s.read())
                    break

        # Results
        print(f"\n AUGMENTATION COMPLETE")
        print(f"   Processed: {success_pairs}/{len(pairs)} pairs")
        print(f"   Generated: {total_aug} augmented images")
        print(f"    Data output: {self.output_dir}")
        if self.enable_visualization:
            print(f"     Visualizations: {self.visualization_dir}")
        
        return {
            'processed_pairs': success_pairs,
            'total_pairs': len(pairs),
            'total_augmentations': total_aug,
            'output_directory': self.output_dir,
            'visualization_directory': self.visualization_dir if self.enable_visualization else None
        }


def main():
    """Main execution function"""
    print_usage()
    augmenter = YoloDataAugmenter()
    return augmenter.run()


if __name__ == "__main__":
    main()