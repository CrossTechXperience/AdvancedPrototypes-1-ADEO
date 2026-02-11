#!/usr/bin/env python3
"""
YOLO Project Unified Interface
==============================

Unified CLI for YOLO operations:
- Auto-labeling, class formatting, background changing, albumentation
- Data distribution, training, validation, prediction, export

Usage: python main.py [command] [options] or python main.py (interactive)
"""

import sys
import os
import argparse
from pathlib import Path
from contextlib import contextmanager

# Project setup
PROJECT_ROOT = Path(__file__).parent.absolute()
TOOL_DIRS = [
    'tools/auto_labeling', 'tools/auto_class_format', 
    'tools/background_changer', 'tools/albumentation', 'inference'
]

# Add tool directories to Python path
for tool_dir in TOOL_DIRS:
    tool_path = PROJECT_ROOT / tool_dir
    if tool_path.exists():
        sys.path.insert(0, str(tool_path))

# Import modules
try:
    from auto_labeling import YoloAutoLabeler
    from auto_class_format import YoloAnnotationCorrector
    from background_changer import BackgroundChanger
    from albumentation_process import YoloDataAugmenter
    from auto_data_distribution import DataDistributionHandler
    from run_inference import RunYOLO
    DEPENDENCIES_OK = True
except ImportError as e:
    print(f"⚠️  Missing dependencies: {e}")
    print("Install: pip install ultralytics opencv-python torch albumentations rembg pyyaml")
    DEPENDENCIES_OK = False


@contextmanager
def change_dir(path):
    """Context manager for changing working directory."""
    original = os.getcwd()
    try:
        os.chdir(str(path))
        yield
    finally:
        os.chdir(original)


class YOLOManager:
    """Unified YOLO project manager."""
    
    def __init__(self):
        self.root = PROJECT_ROOT
        self._check_dependencies()
        self.paths = self._setup_paths()
    
    def _check_dependencies(self):
        if not DEPENDENCIES_OK:
            raise RuntimeError("Install dependencies: pip install ultralytics opencv-python torch albumentations rembg pyyaml")
    
    def _setup_paths(self):
        """Configure default paths."""
        return {
            'inference_data': self.root / 'inference' / 'data',
            'inference_augmented': self.root / 'inference' / 'augmented_data',
            'auto_labeling_dir': self.root / 'tools' / 'auto_labeling',
            'auto_class_dir': self.root / 'tools' / 'auto_class_format',
            'bg_changer_dir': self.root / 'tools' / 'background_changer',
            'albumentation_dir': self.root / 'tools' / 'albumentation',
            'inference_dir': self.root / 'inference',
            'training_yaml': self.root / 'inference' / 'training_data.yaml'
        }
    
    def auto_label(self, **kwargs):
        """Auto-label images using YOLO model."""
        with change_dir(self.paths['auto_labeling_dir']):
            labeler = YoloAutoLabeler(**kwargs)
            return labeler.run()
    
    def format_classes(self, **kwargs):
        """Correct class indices in annotations."""
        with change_dir(self.paths['auto_class_dir']):
            formatter = YoloAnnotationCorrector(**kwargs)
            return formatter.run()
    
    def change_backgrounds(self, **kwargs):
        """Change image backgrounds."""
        with change_dir(self.paths['bg_changer_dir']):
            changer = BackgroundChanger(**kwargs)
            return changer.batch_process()
    
    def augment_data(self, **kwargs):
        """Run albumentation."""
        with change_dir(self.paths['albumentation_dir']):
            augmenter = YoloDataAugmenter(**kwargs)
            return augmenter.run()
    
    def distribute_data(self, **kwargs):
        """Organize data into train/val/test splits."""
        with change_dir(self.paths['inference_dir']):
            distributor = DataDistributionHandler()
            return distributor.organize_data(**kwargs)
    
    def train(self, model="yolov8n.pt", data=None, **kwargs):
        """Train YOLO model."""
        data = data or str(self.paths['training_yaml'])
        with change_dir(self.paths['inference_dir']):
            yolo = RunYOLO(model, data)
            return yolo.train(**kwargs)
    
    def validate(self, model, data=None, **kwargs):
        """Validate YOLO model."""
        data = data or str(self.paths['training_yaml'])
        with change_dir(self.paths['inference_dir']):
            yolo = RunYOLO(model, data)
            return yolo.validate(data=data, **kwargs)
    
    def predict(self, model, source, **kwargs):
        """Run YOLO prediction."""
        with change_dir(self.paths['inference_dir']):
            yolo = RunYOLO(model)
            return yolo.predict(source=source, **kwargs)
    
    def export(self, model, format="onnx", **kwargs):
        """Export YOLO model."""
        with change_dir(self.paths['inference_dir']):
            yolo = RunYOLO(model)
            return yolo.export(format=format, **kwargs)
    
    def show_paths(self):
        """Display configured paths and their status."""
        print("\n📁 Default Paths:")
        print("=" * 50)
        for name, path in self.paths.items():
            status = "✓" if path.exists() else "❌"
            print(f"{name:20} → {path} ({status})")
        print("=" * 50)


def create_parser():
    """Create command-line argument parser."""
    parser = argparse.ArgumentParser(description='🔧 YOLO Manager - Unified CLI')
    subs = parser.add_subparsers(dest='cmd', help='Available operations')
    
    # Operations
    operations = {
        'label': ('Auto-label images', {
            'model': 'Model path',
            'input': 'Input folder', 
            'confidence': ('Confidence threshold', float, 0.5)
        }),
        'format': ('Correct class indices', {
            'reference': 'Reference classes file',
            'data': 'Data directory'
        }),
        'background': ('Change backgrounds', {
            'input': 'Input directory',
            'output': 'Output directory',
            'random-colors': ('Use random colors', 'store_true')
        }),
        'augment': ('albumentation', {
            'data': 'Data directory',
            'count': ('Augmentations per image', int, 3)
        }),
        'distribute': ('Organize train/val/test', {
            'data': 'Data directory',
            'augmented': 'Augmented data directory',
            'output': ('Output directory', str, 'training_data'),
            'train-ratio': ('Training ratio', float, 0.7),
            'val-ratio': ('Validation ratio', float, 0.2),
            'test-ratio': ('Test ratio', float, 0.1)
        }),
        'train': ('Train model', {
            'model': ('Base model', str, 'yolov8n.pt'),
            'data': 'Data YAML file',
            'epochs': ('Training epochs', int, 100),
            'batch': ('Batch size', int, 16),
            'imgsz': ('Image size', int, 640)
        }),
        'predict': ('Run prediction', {
            'model': ('Model path', str, None, True),
            'source': ('Source path', str, None, True),
            'conf': ('Confidence threshold', float, 0.25),
            'save': ('Save results', 'store_true')
        }),
        'export': ('Export model', {
            'model': ('Model path', str, None, True),
            'format': ('Export format', str, 'onnx')
        }),
        'paths': ('Show default paths', {})
    }
    
    for cmd, (help_text, args) in operations.items():
        sub = subs.add_parser(cmd, help=help_text)
        for arg, config in args.items():
            if isinstance(config, tuple):
                if len(config) == 4:  # (help, type, default, required)
                    help_text, arg_type, default, required = config
                    sub.add_argument(f'--{arg}', help=help_text, type=arg_type, 
                                   default=default, required=required)
                elif len(config) == 3:  # (help, type, default)
                    help_text, arg_type, default = config
                    sub.add_argument(f'--{arg}', help=help_text, type=arg_type, default=default)
                elif len(config) == 2:  # (help, action)
                    help_text, action = config
                    sub.add_argument(f'--{arg}', help=help_text, action=action)
            else:  # Just help text
                sub.add_argument(f'--{arg}', help=config)
    
    return parser


def interactive_menu():
    """Interactive menu interface."""
    if not DEPENDENCIES_OK:
        print("❌ Install dependencies first")
        return
    
    manager = YOLOManager()
    operations = {
        '1': ('Auto-labeling', lambda: manager.auto_label()),
        '2': ('Class format correction', lambda: manager.format_classes()),
        '3': ('Background changer', lambda: manager.change_backgrounds()),
        '4': ('Albumentation', lambda: manager.augment_data()),
        '5': ('Data distribution', lambda: manager.distribute_data()),
        '6': ('Train model', lambda: _train_interactive(manager)),
        '7': ('Predict', lambda: _predict_interactive(manager)),
        '8': ('Export model', lambda: _export_interactive(manager)),
        '9': ('Show paths', lambda: manager.show_paths())
    }
    
    while True:
        print(f"\n🔧 YOLO Manager")
        print("=" * 30)
        for key, (name, _) in operations.items():
            print(f"{key}. {name}")
        print("0. Exit")
        print("=" * 30)
        
        choice = input("Choice: ").strip()
        if choice == '0':
            print("👋 Goodbye!")
            break
        elif choice in operations:
            try:
                print(f"\n⚡ Running {operations[choice][0]}...")
                result = operations[choice][1]()
                print(f"✅ {operations[choice][0]} completed!")
            except Exception as e:
                print(f"❌ Error: {e}")
        else:
            print("❌ Invalid choice")


def _train_interactive(manager):
    """Interactive training setup."""
    model = input("Model (yolov8n.pt): ") or "yolov8n.pt"
    data = input("Data YAML (training_data.yaml): ") or "training_data.yaml"
    epochs = int(input("Epochs (100): ") or "100")
    return manager.train(model=model, data=data, epochs=epochs)


def _predict_interactive(manager):
    """Interactive prediction setup."""
    model = input("Model path: ").strip()
    source = input("Source: ").strip()
    if not model or not source:
        raise ValueError("Model and source required")
    return manager.predict(model=model, source=source)


def _export_interactive(manager):
    """Interactive export setup."""
    model = input("Model path: ").strip()
    format_type = input("Format (onnx): ") or "onnx"
    if not model:
        raise ValueError("Model path required")
    return manager.export(model=model, format=format_type)


def main():
    """Main entry point."""
    # Interactive mode if no arguments
    if len(sys.argv) == 1:
        interactive_menu()
        return
    
    # Command-line mode
    parser = create_parser()
    args = parser.parse_args()
    
    if not DEPENDENCIES_OK:
        print("❌ Install dependencies first")
        return
    
    try:
        manager = YOLOManager()
        
        # Execute command
        if args.cmd == 'label':
            kwargs = {k: v for k, v in vars(args).items() if v is not None and k != 'cmd'}
            manager.auto_label(**kwargs)
        elif args.cmd == 'format':
            kwargs = {k: v for k, v in vars(args).items() if v is not None and k != 'cmd'}
            manager.format_classes(**kwargs)
        elif args.cmd == 'background':
            kwargs = {k: v for k, v in vars(args).items() if v is not None and k != 'cmd'}
            manager.change_backgrounds(**kwargs)
        elif args.cmd == 'augment':
            kwargs = {k: v for k, v in vars(args).items() if v is not None and k != 'cmd'}
            manager.augment_data(**kwargs)
        elif args.cmd == 'distribute':
            kwargs = {k: v for k, v in vars(args).items() if v is not None and k != 'cmd'}
            manager.distribute_data(**kwargs)
        elif args.cmd == 'train':
            kwargs = {k: v for k, v in vars(args).items() if v is not None and k not in ['cmd', 'model', 'data']}
            manager.train(model=args.model, data=args.data, **kwargs)
        elif args.cmd == 'predict':
            kwargs = {k: v for k, v in vars(args).items() if v is not None and k not in ['cmd', 'model', 'source']}
            manager.predict(model=args.model, source=args.source, **kwargs)
        elif args.cmd == 'export':
            kwargs = {k: v for k, v in vars(args).items() if v is not None and k not in ['cmd', 'model', 'format']}
            manager.export(model=args.model, format=args.format, **kwargs)
        elif args.cmd == 'paths':
            manager.show_paths()
        else:
            parser.print_help()
            
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()