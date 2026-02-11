import os
import glob
import shutil


def print_usage_instructions():
    """Print concise usage instructions."""
    print("="*60)
    print("  YOLO ANNOTATION CORRECTION TOOL")
    print("="*60)
    print(" REQUIRED FILES:")
    print("   • reference_classes.txt (master class list)")
    print("   • data/classes.txt (current annotation classes)")
    print("   • data/*.txt (YOLO annotation files)")
    print("   • data/*.png/jpg/jpeg (images)")
    print()
    print(" PROCESS:")
    print("   • Maps class indices to reference classes")
    print("   • Copies images and corrected annotations to 'annotation_results/'")
    print("   • Creates 'new_reference_classes.txt' with any new classes")
    print("   • Preserves original files")
    print()
    print("CUSTOM USAGE:")
    print("   from auto_class_format import YoloAnnotationCorrector")
    print("   corrector = YoloAnnotationCorrector('reference_classes.txt', 'data', 'annotation_results')")
    print("   results = corrector.run()")
    print("="*60)


class YoloAnnotationCorrector:
    """Correct YOLO annotation class indices based on reference classes"""
    
    def __init__(self, reference_path="reference_classes.txt", data_dir="data", output_dir="annotation_results"):
        self.reference_path = reference_path
        self.data_dir = data_dir
        self.output_dir = output_dir
        self.format_path = os.path.join(data_dir, "classes.txt")
        
    def load_classes(self, file_path):
        """Load class names from a text file."""
        with open(file_path, 'r', encoding='utf-8') as f:
            return [line.strip() for line in f.readlines() if line.strip()]

    def save_reference_classes(self, reference_classes, file_path):
        """Save reference classes to file."""
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(reference_classes) + '\n')

    def create_class_mapping(self, reference_classes, format_classes):
        """Create mapping between classes and save new reference classes to output directory."""
        mapping = {}
        new_classes_added = []
        
        for id, class_name in enumerate(format_classes):
            if class_name in reference_classes:
                mapping[id] = reference_classes.index(class_name)
            else:
                reference_classes.append(class_name)
                new_classes_added.append(class_name)
                mapping[id] = len(reference_classes) - 1
                print(f"New class '{class_name}' added at index {len(reference_classes) - 1}")
        
        # Always save updated reference classes to output directory
        new_reference_path = os.path.join(self.output_dir, 'new_reference_classes.txt')
        self.save_reference_classes(reference_classes, new_reference_path)
        if new_classes_added:
            print(f"New classes added: {new_classes_added}")
        print(f"✓ Saved updated classes to: new_reference_classes.txt")
        
        return mapping

    def process_annotation_file(self, file_path, class_mapping):
        """Process annotation file to update class indices and copy corresponding image."""
        # Correct annotations
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = []
            for line in f:
                if not line.strip():
                    lines.append(line)
                    continue
                parts = line.strip().split()
                try:
                    class_id = int(parts[0])
                    if class_id in class_mapping:
                        parts[0] = str(class_mapping[class_id])
                    else:
                        print(f"Warning: Class {class_id} not found in mapping")
                    lines.append(' '.join(parts) + '\n')
                except (ValueError, IndexError):
                    lines.append(line)
        
        # Save corrected annotation
        filename = os.path.basename(file_path)
        output_path = os.path.join(self.output_dir, filename)
        with open(output_path, 'w', encoding='utf-8') as f:
            f.writelines(lines)
        
        # Copy corresponding image
        base_name = os.path.splitext(filename)[0]
        for ext in ['.png', '.jpg', '.jpeg']:
            img_path = os.path.join(self.data_dir, base_name + ext)
            if os.path.exists(img_path):
                shutil.copy2(img_path, self.output_dir)
                break

    def validate_files(self):
        """Validate required files exist."""
        missing_files = []
        for path, desc in [(self.reference_path, "reference classes"), (self.format_path, "data classes")]:
            if not os.path.exists(path):
                missing_files.append((path, desc))
        return missing_files

    def run(self):
        """Execute complete annotation correction process"""
        print("  YOLO Annotation Correction")
        
        # Validate required files
        missing_files = self.validate_files()
        if missing_files:
            for path, desc in missing_files:
                print(f" Missing: {path} ({desc})")
            return None
        
        # Setup output directory
        os.makedirs(self.output_dir, exist_ok=True)
        print(f"✓ Output directory: {self.output_dir}")
        
        # Load and map classes
        reference_classes = self.load_classes(self.reference_path)
        format_classes = self.load_classes(self.format_path)
        class_mapping = self.create_class_mapping(reference_classes, format_classes)
        
        print(f"✓ Class mapping: {class_mapping}")
        
        # Process annotation files
        annotation_files = [f for f in glob.glob(f"{self.data_dir}/*.txt") if 'classes.txt' not in f]
        if not annotation_files:
            print(" No annotation files found")
            return None
        
        print(f"✓ Processing {len(annotation_files)} files...")
        processed_files = []
        for file_path in annotation_files:
            self.process_annotation_file(file_path, class_mapping)
            filename = os.path.basename(file_path)
            processed_files.append(filename)
            print(f"   • {filename}")
        
        print(f"\n Complete! Check '{self.output_dir}/' folder")
        
        return {
            'processed_files': len(processed_files),
            'total_files': len(annotation_files),
            'class_mapping': class_mapping,
            'output_directory': self.output_dir
        }

def main():
    """Main execution function"""
    print_usage_instructions()
    
    # Quick confirmation
    if input("\nProceed? (y/n): ").strip().lower() not in ['y', 'yes']:
        print("Cancelled.")
        return
    
    corrector = YoloAnnotationCorrector()
    return corrector.run()

if __name__ == "__main__":
    main()