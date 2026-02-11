import os
import argparse
import subprocess
from pathlib import Path
from typing import Dict, Optional

import yaml
import torch

try:
    from ultralytics import YOLO
except ImportError:
    print("Installing ultralytics...")
    subprocess.check_call(["pip", "install", "ultralytics"])
    from ultralytics import YOLO


class RunYOLO:
    """YOLO model manager for training, validation, and prediction."""
    
    def __init__(self, model_path: Optional[str] = None, data_yaml: Optional[str] = None):
        """Initialize RunYOLO with model and data paths."""
        self.model_path = model_path or "yolov9t.pt"
        self.data_yaml = data_yaml or "training_data.yaml"
        self.model = None
        self.class_names = None
        self._load_model()
    
    def _load_model(self):
        """Load the YOLO model and extract class names."""
        try:
            self.model = YOLO(self.model_path)
            print(f"Loaded model: {self.model_path}")
            
            if hasattr(self.model, 'names'):
                self.class_names = self.model.names
                print(f"Classes: {self.class_names}")
        except Exception as e:
            raise RuntimeError(f"Failed to load model: {e}")
    
    def _get_device(self, device: str = "auto") -> str:
        """Get appropriate device for training/inference."""
        if device != "auto":
            return device
        
        if torch.cuda.is_available():
            print("Using GPU (CUDA available)")
            return "0"
        else:
            print("Using CPU (CUDA not available)")
            return "cpu"
    
    def train(self, epochs: int = 100, batch_size: int = 16, imgsz: int = 640,
              project: str = "runs/train", name: str = "exp", workers: int = 8,
              device: str = "auto", patience: int = 50, save_period: int = -1,
              resume: bool = False, pretrained: bool = True):
        """Train the YOLO model."""
        if not self.data_yaml:
            raise ValueError("Data YAML path required.")
        
        device = self._get_device(device)
        print(f"Training with {self.data_yaml} on {device}")
        
        args = {
            'data': self.data_yaml, 'epochs': epochs, 'batch': batch_size,
            'imgsz': imgsz, 'project': project, 'name': name, 'workers': workers,
            'device': device, 'patience': patience, 'save_period': save_period,
            'resume': resume, 'pretrained': pretrained
        }
        
        try:
            results = self.model.train(**args)
            print(f"Training completed: {os.path.join(project, name)}")
            
            # Load best model if available
            best_path = os.path.join(project, name, "weights", "best.pt")
            if os.path.exists(best_path):
                self.model_path = best_path
                self._load_model()
            
            return results
        except Exception as e:
            raise RuntimeError(f"Training failed: {e}")
    
    def validate(self, data: Optional[str] = None, batch_size: int = 16, 
                 imgsz: int = 640, project: str = "runs/val", name: str = "exp") -> Dict:
        """Validate the model on a dataset."""
        data = data or self.data_yaml
        if not data:
            raise ValueError("Validation data path required")
        
        args = {'data': data, 'batch': batch_size, 'imgsz': imgsz, 'project': project, 'name': name}
        
        try:
            results = self.model.val(**args)
            print(f"Validation completed: {os.path.join(project, name)}")
            return results
        except Exception as e:
            raise RuntimeError(f"Validation failed: {e}")
    
    def export(self, format: str = "onnx", imgsz: int = 640, half: bool = False,
               project: str = "runs/export", name: str = "exp") -> str:
        """Export the model to various formats."""
        args = {'format': format, 'imgsz': imgsz, 'half': half, 'project': project, 'name': name}
        
        try:
            exported_path = self.model.export(**args)
            print(f"Exported: {exported_path}")
            return exported_path
        except Exception as e:
            raise RuntimeError(f"Export failed: {e}")


def parse_args():
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(description='YOLO operations CLI')
    subparsers = parser.add_subparsers(dest='mode', help='Operation mode')
    
    # Common arguments helper
    def add_common_args(p, model_required=True):
        p.add_argument('--model', type=str, required=model_required, help='Model path')
        p.add_argument('--batch', type=int, default=16, help='Batch size')
        p.add_argument('--imgsz', type=int, default=640, help='Image size')
    
    # Train
    train_p = subparsers.add_parser('train', help='Train model')
    add_common_args(train_p, False)
    train_p.add_argument('--data', type=str, required=True, help='Data YAML file')
    train_p.add_argument('--epochs', type=int, default=100, help='Training epochs')
    train_p.add_argument('--device', type=str, default='auto', help='Device (auto/cpu/0/1/etc.)')
    
    # Validate
    val_p = subparsers.add_parser('val', help='Validate model')
    add_common_args(val_p)
    val_p.add_argument('--data', type=str, required=True, help='Data YAML file')
    
    # Export
    exp_p = subparsers.add_parser('export', help='Export model')
    add_common_args(exp_p)
    exp_p.add_argument('--format', type=str, default='onnx', help='Export format')
    exp_p.add_argument('--half', action='store_true', help='FP16 precision')
    
    
    return parser.parse_args()


def main():
    """Main CLI entry point."""
    import sys
    
    # Check if no arguments provided
    if len(sys.argv) == 1:
        print("\n=== YOLO Training System ===")
        print("\nUsage examples:")
        print("  python run_inference.py train --model yolov8n.pt --data training_data.yaml --epochs 100")
        print("  python run_inference.py val --model best.pt --data training_data.yaml")
        print("  python run_inference.py export --model best.pt --format onnx")
        print("\nFirst, organize your data:")
        print("  python auto_data_distribution.py")
        print("\nFor help:")
        print("  python run_inference.py --help")
        return
    
    args = parse_args()
    
    # Initialize YOLO only when we have a specific operation
    print(f"\nInitializing YOLO for {args.mode} operation...")
    yolo = RunYOLO(getattr(args, 'model', None), getattr(args, 'data', None))
    
    if args.mode == 'train':
        yolo.train(epochs=args.epochs, batch_size=args.batch, imgsz=args.imgsz, device=args.device)
    elif args.mode == 'val':
        yolo.validate(data=args.data, batch_size=args.batch, imgsz=args.imgsz)
    elif args.mode == 'export':
        yolo.export(format=args.format, imgsz=args.imgsz, half=args.half)
    else:
        print(f"Unknown mode: {args.mode}")
        print("Available modes: train, val, export")


if __name__ == "__main__":
    main()