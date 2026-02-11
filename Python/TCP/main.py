import os
import argparse
from pathlib import Path
from server import Server

os.environ['MEGAPOSE_DATA_DIR'] = os.path.abspath("./local_data")
from megapose.config import LOCAL_DATA_DIR

def create_parser():
    """Create command line argument parser"""
    parser = argparse.ArgumentParser(description='VR 3D Object Detection System')
    parser.add_argument('--host', default='0.0.0.0', help='Server IP address')
    parser.add_argument('--port', type=int, default=8888, help='Server port')
    parser.add_argument('--treatment', default='megapose', choices=['megapose'], help='Treatment type')
    parser.add_argument('--megapose-model', default='megapose-1.0-RGB-multi-hypothesis',
                       choices=['megapose-1.0-RGB', 'megapose-1.0-RGBD', 
                               'megapose-1.0-RGB-multi-hypothesis', 
                               'megapose-1.0-RGB-multi-hypothesis-icp'],
                       help='MegaPose model')
    parser.add_argument('--gui', action='store_true', help='Enable GUI')
    parser.add_argument('--no-save', action='store_true', help='Disable saving')
    parser.add_argument('--save-dir', default=LOCAL_DATA_DIR / "received_images", help='Save directory')
    parser.add_argument('--mesh-dir', default=LOCAL_DATA_DIR / 'meshes', help='Mesh directory')
    return parser

def load_treatment(args):
    """Load the specified treatment"""
    # Only treatment for the moment
    if args.treatment != 'megapose':
        return None
    
    try:
        from megapose_treatment import MegaPoseTreatment
        treatment = MegaPoseTreatment(args.megapose_model, args.gui)
        
        if os.path.exists(args.mesh_dir):
            print(f" - Loading meshes from: {args.mesh_dir}")
            load_meshes_from_directory(treatment, args.mesh_dir)
        
        print(" - MegaPose treatment initialized")
        return treatment
    except ImportError as e:
        print(f"Error: Cannot import MegaPoseTreatment: {e}")
        return None

def main():
    print("=== VR 3D Object Detection System ===")
    
    args = create_parser().parse_args()
    
    # Display configuration
    config_items = [
        f"Host: {args.host}:{args.port}",
        f"Treatment: {args.treatment}",
        f"GUI: {'Enabled' if args.gui else 'Disabled'}",
        f"Saving: {'Enabled' if not args.no_save else 'Disabled'}"
    ]
    
    if args.treatment == 'megapose':
        config_items.insert(2, f"Model: {args.megapose_model}")
    if not args.no_save:
        config_items.append(f"Save Dir: {args.save_dir}")
    
    print("Configuration:")
    for item in config_items:
        print(f" - {item}")
    
    treatment = load_treatment(args)
    if not treatment:
        return
    
    server = Server(args.host, args.port, treatment, not args.no_save, args.save_dir)
    
    try:
        server.start_server()
    except KeyboardInterrupt:
        print("\nShutdown requested...")
        server.stop_server()
        
        session_info = server.get_session_info()
        if session_info['save_enabled'] and session_info['frames_received'] > 0:
            print(f"\n=== Session Information ===")
            for key, label in [('session_id', 'Session ID'), ('frames_received', 'Frames'), ('save_directory', 'Data saved in')]:
                print(f"{label}: {session_info[key]}")


def load_meshes_from_directory(treatment, mesh_dir):
    """Automatically loads meshes from a directory"""
    for file_path in Path(mesh_dir).glob("*.[po][lb][yj]"):
        try:
            treatment.add_object_mesh(file_path.stem, str(file_path), "mm")
            print(f"   - Mesh loaded: {file_path.stem} ({file_path.name})")
        except Exception as e:
            print(f"   - Loading error {file_path.name}: {e}")


if __name__ == "__main__":
    main()
