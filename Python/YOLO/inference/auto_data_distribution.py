import shutil
import random
from pathlib import Path
import yaml


class DataDistributionHandler:
    """Distributes YOLO training data: manual data across train/val/test, augmented data only in train."""
    
    def __init__(self, train_ratio=0.7, val_ratio=0.2, test_ratio=0.1):
        if abs(train_ratio + val_ratio + test_ratio - 1.0) > 1e-6:
            raise ValueError("Ratios must sum to 1.0")
            
        self.train_ratio = train_ratio
        self.val_ratio = val_ratio
        self.test_ratio = test_ratio
        self.image_formats = {'.jpg', '.jpeg', '.png', '.bmp', '.tif', '.tiff'}
        
    def _get_paired_files(self, directory):
        """Get paired image and label files from directory."""
        paired_files = []
        for img_file in Path(directory).iterdir():
            if img_file.suffix.lower() in self.image_formats:
                label_file = img_file.with_suffix('.txt')
                if label_file.exists():
                    paired_files.append((img_file, label_file))
        return paired_files
    
    def _create_dirs(self, output_dir):
        """Create YOLO directory structure."""
        for split in ['train', 'val', 'test']:
            for subdir in ['images', 'labels']:
                (Path(output_dir) / split / subdir).mkdir(parents=True, exist_ok=True)
                
    def _copy_files(self, img_path, label_path, output_dir, split):
        """Copy image-label pair to destination."""
        output_path = Path(output_dir)
        shutil.copy2(img_path, output_path / split / 'images' / img_path.name)
        shutil.copy2(label_path, output_path / split / 'labels' / label_path.name)
        
    def organize_data(self, data_dir="data", augmented_dir="augmented_data", output_dir="training_data", seed=None):
        """Organize data for YOLO training."""
        if seed:
            random.seed(seed)
            
        print(f"Organizing data: {data_dir} + {augmented_dir} -> {output_dir}")
        
        # Create directory structure
        self._create_dirs(output_dir)
        
        # Process manual data
        paired_files = self._get_paired_files(data_dir)
        if not paired_files:
            print("No paired files found in data directory")
            return
            
        random.shuffle(paired_files)
        total = len(paired_files)
        train_count = int(total * self.train_ratio)
        val_count = int(total * self.val_ratio)
        
        counts = {'train': 0, 'val': 0, 'test': 0}
        
        for i, (img_path, label_path) in enumerate(paired_files):
            if i < train_count:
                split = 'train'
            elif i < train_count + val_count:
                split = 'val'
            else:
                split = 'test'
            self._copy_files(img_path, label_path, output_dir, split)
            counts[split] += 1
        
        # Process augmented data (train only)
        augmented_count = 0
        aug_dir = Path(augmented_dir)
        if aug_dir.exists():
            for subdir in aug_dir.iterdir():
                if subdir.is_dir():
                    for img_path, label_path in self._get_paired_files(subdir):
                        self._copy_files(img_path, label_path, output_dir, 'train')
                        augmented_count += 1
        
        # Create classes files
        self._create_classes_files(data_dir, output_dir)
        
        # Update YAML
        self._update_yaml(output_dir, counts, augmented_count)
        
        print(f"✓ Training: {counts['train'] + augmented_count} ({counts['train']} manual + {augmented_count} augmented)")
        print(f"✓ Validation: {counts['val']} (manual only)")
        print(f"✓ Test: {counts['test']} (manual only)")
        
        return counts, augmented_count
    
    def _create_classes_files(self, data_dir, output_dir):
        """Create classes.txt files in each split directory."""
        classes_file = Path(data_dir) / 'classes.txt'
        if classes_file.exists():
            classes_content = classes_file.read_text().strip()
        else:
            classes_content = "Heat_Gun_Makita\nHeat_Gun_Bosch\nScrewdriver_Metabo"
            
        for split in ['train', 'val', 'test']:
            (Path(output_dir) / split / 'classes.txt').write_text(classes_content)
            
    def _update_yaml(self, output_dir, counts, augmented_count):
        """Update training_data.yaml configuration."""
        classes_file = Path(output_dir) / 'train' / 'classes.txt'
        classes = [line.strip() for line in classes_file.read_text().split('\n') if line.strip()]
        
        config = {
            'names': classes,
            'nc': len(classes),
            'path': '.',
            'test': f'{output_dir}/test',
            'train': f'{output_dir}/train',
            'val': f'{output_dir}/val'
        }
        
        with open('training_data.yaml', 'w') as f:
            yaml.dump(config, f, default_flow_style=False)


if __name__ == "__main__":
    # Simple usage: organize data with default settings
    handler = DataDistributionHandler()
    handler.organize_data()