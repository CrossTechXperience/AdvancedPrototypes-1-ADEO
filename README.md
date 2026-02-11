# CrossTechExperience Project: LEROY MERLIN VR-XR Training

The LEROY MERLIN VR-XR Training project is part of the CrossTechXperience (CTX) project, a cross-border initiative that aims to create a dynamic ecosystem around immersive, interactive and gaming technologies in the regions of northern France, Wallonia and West Flanders.

## 🎯 Overview

Leroy Merlin, a French-headquartered home improvement and gardening retailer, faces challenges in training sales staff due to the constant introduction of new products. This project provides an AI-powered Virtual Reality (VR) solution using Meta Quest 3 headsets to create immersive learning experiences for sales staff.

### Key Features

- **AI-Powered Object Detection**: Real-time detection of Leroy Merlin tools using YOLO models
- **3D Pose Estimation**: MegaPose integration for accurate object pose estimation
- **VR Training Environment**: Immersive 3D environments for interactive learning
- **Multi-Brand Support**: Compatible with various tool brands (Bosch, Makita, Metabo)
- **Dual System Architecture**: 
  - **YOLO System**: Model training, data preparation, and object detection pipeline
  - **TCP Server**: Real-time communication between Unity VR and Python AI backend
- **Comprehensive Training Pipeline**: Complete data preparation, augmentation, and model training tools

## 🏗️ Project Structure

```
CTX-JG/
├── CTX-LeroyMerlinTraining-Unity/    # Unity VR Application
│   ├── Assets/CTX/                   # Main CTX assets
│   │   ├── ObjectDetection/          # Object detection VR scenes
│   │   ├── MetaQuestCameraAccess/         # Camera access functionality
│   │   └── Pose estimation/              # TCP communication and spatial localization
│   └── Build/                        # Unity build outputs (APK files)
├── Python/                           # Python AI Backend
│   ├── CTXenv/                       # Virtual environment (created when following the installation procedure)
│   ├── tcp/                          # TCP Server (Unity ↔ Python communication)
│   │   ├── main.py                   # Main TCP server application
│   │   ├── server.py                 # TCP server implementation
│   │   ├── megapose_treatment.py     # MegaPose pose estimation
│   │   ├── meshes/                   # 3D object meshes
│   │   └── received_frames/          # Received frame data storage
│   ├── yolo/                         # YOLO Object Detection System
│   │   ├── main.py                   # Unified YOLO CLI interface
│   │   ├── inference/                # Training and inference
│   │   │   ├── models/               # Trained model storage
│   │   │   │   ├── v1_bureau/        # Version 1 models
│   │   │   │   └── v2_bureau_kube/   # Version 2 models  
│   │   │   ├── run_inference.py      # YOLO training/validation/export
│   │   │   ├── auto_data_distribution.py # Data split management
│   │   │   ├── training_data.yaml    # Training configuration
│   │   │   ├── Data/                 # Raw labeled dataset for training
│   │   │   ├── augmented_data/       # Generated augmented data for training
│   │   │   └── training_data/        # Organized train/val/test splits
│   │   ├── samples/                  # Sample data organized by class
│   │   └── tools/                    # Specialized processing tools
│   │       ├── auto_labeling/        # Generate annotations with pre-trained models
│   │       ├── auto_class_format/    # Correct/normalize class indices
│   │       ├── background_changer/   # AI-powered background removal/replacement
│   │       └── albumentation/        # Retail-optimized data augmentation
│   ├── environment_ctxBop.yml        # Conda environment configuration
│   └── requirements.txt              # Python dependencies
├── dataset/                          # Training data and conversion tools
│   └── tools/                        # Data preparation utilities
└── local_data/                       # Models and cached data (must be downloaded)
```

## 🚀 Quick Start

### Prerequisites

#### Hardware Requirements
- **Meta Quest 3/3S** running Horizon OS v74 or higher
- **PC** with CUDA-compatible GPU (recommended)
- **CUDA 11.1+** for GPU acceleration

#### Software Requirements
- **Unity 6000.0.42f1** or compatible version
- **Python 3.8+**
- **Git** for version control

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Ju974/CTX-JG.git
   cd CTX-JG
   ```

2. **Set up Python Virtual Environment**
   
   Creating a virtual environment is highly recommended to avoid dependency conflicts:
   
   ```bash
   # Navigate to the Python folder
   cd Python
   
   # Create virtual environment named CTXenv
   python -m venv CTXenv
   
   # Activate the virtual environment
   # On Windows:
   CTXenv\Scripts\activate
   
   # On macOS/Linux:
   source CTXenv/bin/activate

   ```

3. **Install Python dependencies**
   ```bash
   # Make sure CTXenv is activated, then install dependencies
   python.exe -m pip install --upgrade pip
   pip install -r requirements.txt

4. **Unity Setup**
   - Open Unity Hub
   - Add the `CTX-LeroyMerlinTraining-Unity` folder as a project
   - Install required packages:
     - Meta MRUK (com.meta.xr.mrutilitykit, v74.0.0+)
     - Unity Sentis (com.unity.sentis, v2.1.1)

## 🎮 Usage

### Running the TCP Server

The TCP server handles pose estimation (MegaPose) and communicates with Unity via TCP for real-time object pose estimation.

```bash
# First, activate the virtual environment
cd Python
conda activate MegaPose   # macOS/Linux see https://github.com/megapose6d/megapose6d

# Then navigate to tcp folder and run the server (local data must be present within this directory)
cd tcp

# Basic usage (default: host=0.0.0.0, port=8888)
python main.py
```

**Command Line Arguments:**
- `--host`: Server IP address (default: `0.0.0.0`)
- `--port`: Server port (default: `8888`)
- `--treatment`: Treatment type (default: `megapose`)
- `--megapose-model`: MegaPose model variant (default: `megapose-1.0-RGB-multi-hypothesis`)
- `--gui`: Enable GUI interface
- `--no-save`: Disable image saving
- `--save-dir`: Custom save directory
- `--mesh-dir`: Directory containing 3D meshes

### YOLO Object Detection System

The YOLO system provides a complete pipeline for training custom object detection models specialized for retail tool detection.

#### Quick Start

```bash
# Activate the virtual environment first
cd Python
source CTXenv/bin/activate  # macOS/Linux
# or
CTXenv\Scripts\activate     # Windows

# Navigate to yolo folder
cd yolo

# Interactive mode
python main.py

# Export trained model for Unity
python main.py export --model path/to/model.pt --format onnx
```

#### Individual Tools Usage

You can also use specialized tools directly:

**Auto-Labeling**: Generate annotations using pre-trained models
```bash
cd tools/auto_labeling
python auto_labeling.py
```

**Background Removal**: Remove/replace backgrounds for data augmentation
```bash
cd tools/background_changer
python background_changer.py
```

**Data Augmentation**: Generate realistic variations for retail environments
```bash
cd tools/albumentation
python albumentation_process.py
```

**Class Format Correction**: Normalize class indices across datasets
```bash
cd tools/auto_class_format
python auto_class_format.py
```

#### Supported Tool Classes

- **heat_gun_makita**: Makita heat guns
- **heat_gun_bosch**: Bosch heat guns  
- **screwdriver_metabo**: Metabo screwdrivers

#### Available Models

The YOLO models are organized in versioned directories:

**V1 Models** (`inference/models/v1_bureau/`):
- **CTXv1_albumentation.pt**: Model trained with albumentation augmentation
- **CTXv1_background_changer.pt**: Model trained with background changing
- **CTXv1_no_transformation.pt**: Model trained without data augmentation

**V2 Models** (`inference/models/v2_bureau_kube/`):
- **CTX_v2_albumentation_backgroundchanger.pt**: Combined augmentation model
- **CTX_v2_no_transformation.pt**: Baseline model without augmentation

### Unity VR Application

1. **Build Configuration**
   - Set platform to Android
   - Configure for Meta Quest 3
   - Enable developer mode on headset and update it.

2. **Scene Setup**
   - Training scenes: `Assets/CTX/ObjectDetection/Scenes/Training/`
   - Passthrough scenes: `Assets/CTX/ObjectDetection/Scenes/Passthrough/`

3. **Deploy to Quest**
   - Build and run from Unity
   - Or use pre-built APK files from `CTX-LeroyMerlinTraining-Unity/Build/`

## 🤖 AI Models

### Object Detection (YOLO)
- **Models**: YOLOv8 variants
- **Classes**: Heat guns (Bosch, Makita) and screwdrivers (Metabo)
- **Format**: PyTorch (.pt) for training, ONNX for Unity Sentis integration

### 3D Pose Estimation (MegaPose)
- **Purpose**: Accurate 6D pose estimation for detected objects
- **Models**: Multiple MegaPose variants (RGB, RGBD, multi-hypothesis)
- **Integration**: TCP server provides pose data to Unity for 3D object placement
- **Mesh Support**: Automatic loading of 3D object meshes from local directory ( must be downloaded  manually )

## 📄 License

This project is part of the CrossTechXperience initiative. Please check with project maintainers for licensing details.
---
