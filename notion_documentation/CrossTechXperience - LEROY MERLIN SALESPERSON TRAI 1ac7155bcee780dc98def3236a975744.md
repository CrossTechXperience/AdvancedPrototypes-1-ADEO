# CrossTechXperience - LEROY MERLIN SALESPERSON TRAINING.

Status: In progress
Owner: JULIEN
Completion: 0.9032258064516129
Dates: 3 mars 2025 → 31 juillet 2025
Days Off: Lundi de Pâques
 (https://www.notion.so/Lundi-de-P-ques-1c07155bcee7803e9a57c77316b5c3b3?pvs=21), Ascension (https://www.notion.so/Ascension-1c07155bcee780e185c5ee3a25798e90?pvs=21), Fête du travail (https://www.notion.so/F-te-du-travail-1c07155bcee780e39672dde42e3e7705?pvs=21), Pentecôte (https://www.notion.so/Pentec-te-1c07155bcee780dcb913fcf113b62a4e?pvs=21)
Priority: High
Subject: XR items localization (https://www.notion.so/XR-items-localization-1ab7155bcee780afb04eeeefbc1c69dc?pvs=21)
Summary: Dans le cadre de la formation des employés de Leroy Merlin au sein de leur(s) rayon(s) respectif(s), le projet mettra en œuvre des technologies de réalité étendue immersives, interactives et/ou du gaming afin de faciliter ce processus.

JulienGanne-2025-CTX-project

## Original concept

<aside>
💡

This project is the followup of one of the 3 winning projects from Hackathon #1 from CrossTechXperience project. Info about hackathon project can be found here : 
https://github.com/Pixtr0/Adeo-Leroy-Merlin-Trainer-ProofOfConcept

</aside>

# Documentation

<aside>

- A list of definition serving as a support for my project overall :
    
    [Definition](https://www.notion.so/Definition-1b37155bcee780a8bb19dfe51b2e93e4?pvs=21)
    
- A state of the art of existing solutions in the market  :
    
    [State of the art](https://www.notion.so/State-of-the-art-1b27155bcee7804795d8e478bf83a019?pvs=21)
    
- A document about the object recognition system YOLO  :
    
    [How to install Python ?](https://www.notion.so/How-to-install-Python-1b57155bcee7803fa828cfd850fa8f73?pvs=21)
    
    [YOLO](https://www.notion.so/YOLO-1ac7155bcee780e1875dda4758b35be7?pvs=21)
    
- A document about Unreal Engine and its use :
    
    [Unreal Engine](https://www.notion.so/Unreal-Engine-1ac7155bcee780818837c522a1ae8787?pvs=21)
    
    - How to install and use Unreal Engine ?
    - How to integrate Python to Unreal Engine 5 ?
    - How to integrate YOLO in Unreal Engine ?
- A documentation about Unity regarding the project :
    
    [Unity](https://www.notion.so/Unity-1b97155bcee7806aabf9c22d30cb04db?pvs=21)
    
    - How to install Unity ?
    - How to implement YOLO in Unity ?
    - How to create a VR based project ?
</aside>

# **CrossTechXperience - LEROY MERLIN SALESPERSON TRAINING.**

<aside>

# Introduction

The **CrossTechXperience (CTX) project** is a cross-border initiative aimed at creating a dynamic ecosystem around **immersive, interactive, and gaming technologies** in **northern France, Wallonia,** and **West Flanders**.

Supported by the **Interreg France-Wallonie-Vlaanderen** program, CTX seeks to **boost innovation, enhance SME competitiveness, and create jobs** through cross-sector and cross-border collaboration.

CTX focuses on building a strong **network** connecting **local businesses (both creative and traditional), research centers, universities, incubators, and entertainment venues**, including those in the music and creative industries. With **recent tax incentives** and a **shared commitment to progress**, CTX aims to transform the region into a **hub of technological innovation**. 

The project was born during the Rubika hackathon in February 2025. Many student teams had to come up with solutions aiming to solve a specific problematic from Leroy Merlin. 

Leroy Merlin faces challenges in **training sales staff** due to the constant introduction of new products. The current training method is **time-consuming**, **costly**, and **inefficient**. The chosen solution consists of creating **VR-compatible 3D environments** that provide an **immersive learning** experience for sales staff. These virtual environments will feature products from **various brands**, allowing employees to interact with them, learn their features, and be assessed on their knowledge. The environments will be designed to **match each brand’s visual identity** and enable easy updates as product ranges change. Staff can **observe**, **assemble**, and **repair objects**, gaining a deep understanding of product usage and functionality in a short time. This solution will also improve internal communication, especially for the 15 local brands Leroy Merlin promotes. Ultimately, this approach saves time, reduces costs, and enhances employee well-being by minimizing stress and enhancing learning efficiency.

https://www.linkedin.com/showcase/crosstechxperience-ctx/about/ 

---

# Project overview

The **Leroy Merlin training application** leverages gaming and artificial intelligence technologies to address the company's challenge of effectively training its sales staff. This application is being developed through a collaboration between one developer from the LE CLICK innovation center in Mons, Belgium, and two game designers from RUBIKA University in Valenciennes, France.

This document provides a comprehensive overview of the project. It outlines the main features and core functionalities of the application, with the goal of enabling future developers or contributors to understand, maintain, and further develop the project effectively.

## Installation.

A GitHub repository is available to access and clone the project. It includes all the necessary files, source code, and setup instructions required to run both the Unity and Python components of the application. **Please note that the repository is currently private,** you may need to request access from your project supervisor or technical lead.

To simplify the installation process, the provided tutorial includes detailed steps to set up a **Python virtual environment**, ensuring all dependencies are properly isolated and installed. This approach helps prevent conflicts and makes it easier to run the AI backend independently of your system configuration.

Finally, to use the estimation pose model you must download the local data required to run the inference. It includes 3D model for pose estimation and yolo data. Please contact Thierry RAVET from ISIALAB or me ([julien.ganne@uphf.fr](mailto:julien.ganne@uphf.fr)) to get access to this data. 

### Quick Start

Follow these steps to install and run the **Leroy Merlin VR-XR Training Application** on your development machine.

### 1. Clone the Repository

First, clone the project from GitHub (ensure you have access to the private repository):

```bash
git clone https://github.com/Ju974/CTX-JG.git
cd CTX-JG
```

> 🔒 If you encounter a permission error, please contact your project supervisor to be granted access.
> 

---

### 2. Set Up the Python Environment

Navigate to the Python backend and set up a virtual environment:

```bash
cd Python
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
source CTXenv/bin/activate  # macOS/Linux
pip install -r requirements.txt
```

This will install all necessary dependencies for the detection and depth processing services.

### 3. Open the Unity Project

In Unity Hub:

1. Add the project located in `CTX-LeroyMerlinTraining-Unity/`
2. Open the project with Unity version **6000.0.42f1** or newer
3. Install the required packages:
    - Meta MR Utility Kit (v74+)
    - Unity Sentis (v2.1.1)
4. Open Meta XR tools → Project Setup Tool and fix every issues by clicking on Apply All.

Ensure your platform is set to **Android** and that you have **developer mode enabled** on your Meta Quest 3/3S.

---

### 4. Build and Deploy to Meta Quest

You can either:

- Build the app from Unity and deploy it to your headset via USB
    
    **or**
    
- Use one of the pre-built APKs located in the root directory (`CTXv1.apk`, `CTXv2.apk`)

To access Meta Quest’s video stream, you must enable meta quest features. Ensure you have Meta Quest Link configured :

![image.png](image.png)

---

## Introduction

The **training application** is built around two core systems that address key aspects of the learning challenge:

- **Detection System (XR) :** Leveraging the passthrough capabilities of the Meta Quest 3/3S headsets, this system enables real-time recognition of tools used in Leroy Merlin stores. It combines AI models, including **YOLO** for object detection and **Megapose** for spatial pose estimation. The detection system works as a standalone feature for the headset while Megapose requires a computer for the project installed to work. The AI backend, running on a Python server, processes visual data and communicates with the Unity VR application through a TCP protocol.
- **Training System (VR) :** This component offers immersive virtual training rooms designed to replicate the Leroy Merlin store atmosphere. These rooms allow employees to engage with interactive scenarios and product demonstrations, enabling self-guided learning. The application supports multi-brand tool detection (e.g., Bosch, Makita, Metabo) and provides 3D environments where users can manipulate virtual objects and understand the **brand atmosphere**.

This document provides a detailed description of how these systems are designed and implemented. It aims to support future developers or contributors by explaining the application's main features, technical architecture, and usage guidelines. The development of this application began several months after the first Hackathon at RUBIKA and has since evolved into a functional prototype that demonstrates the potential of AI-powered immersive training in retail environments.

---

## Project implementation

## Introduction

This section highlights the main challenges encountered during the development of the detection system, and explains how each of them was addressed:

- **Custom Dataset Creation**: Automating and accelerating the image collection and labeling process.
- **Deep Learning Training**: Effectively training an object detection model on custom tool datasets.
- **Performance Constraints**: Overcoming the limited computing power of the Meta Quest 3 headset.
- **Unity Inference Engine Integration**: Running efficient on-device inference for real-time detection in VR.
- **Position and rotation estimations**: Executing a pose estimation model to determinate detected objects location using XR technology.

The detection system is based on a **deep learning model** trained with a custom dataset created from scratch to be adequate to Leroy Merin problematic. The deep learning model chosen for object detection is **YOLO**, a powerful tool thanks to its ability to detect plenty of objects at the same time. There are several issues about training a custom deep learning model with custom data that we are going to explain in this paragraph.  

---

## Dataset creation

### Introduction

Creating a high-quality dataset is a repetitive but essential step, especially when training models like YOLO. The process is quite simple in theory: numerous images of the target object must be captured, followed by a labeling phase to annotate each image with precise bounding box coordinates.

However, achieving strong model performance requires more than just quantity — **diversity is key**. For comparison, YOLO models trained on large datasets such as COCO use around 1,000 images per class across 80 classes. Similarly, our model must be exposed to a wide variety of image conditions to generalize effectively.

To build a robust detection system, images must reflect different **contexts and variations**, including:

- **Lighting conditions** (natural, artificial, low light)
- **Backgrounds** (plain, cluttered, textured)
- **Object position** and **orientation**
- **Object scale** and **distance** from the camera

**The more diverse the dataset, the better the model can adapt to real-world scenarios**. This variability is crucial in our application, where tools may appear in different positions and environments during VR passthrough detection.

To ease this process, several tools and scripts were developed during the project to simplify dataset creation and enrichment. These utilities are a first step to make it possible to generate a diverse and high-quality dataset, even with limited physical access to the actual tools. By automating tasks such as background replacement and annotation assistance, we were able to significantly reduce manual effort while ensuring the dataset reflects the variability needed for robust model training.

---

### Video to images script

**Source**: `CTX-JG\dataset\tools`

Creating extensive image datasets through manual capture is a repetitive and time-intensive task that significantly impacts productivity, especially when working in small teams with limited resources. The process of taking hundreds of individual photos for training data can consume valuable development time that could be better allocated to model training and optimization.

As a countermeasure, specialized automation tools were developed under this project to enhance dataset creation efficiency. A **Windows batch script** named `videos_to_images.bat` was created specifically to  transform hours of manual work into an automated process.

This script automates the conversion of MP4 videos to PNG images using **FFmpeg**.

- **FFmpeg Command Implementation**
    
    ```
    @echo off
    REM Script batch pour convertir des vidéos en images avec noms uniques
    REM Les images seront toutes dans un même dossier avec des noms uniques
    echo === CONVERSION VIDEO EN IMAGES (FORMAT UNIQUE) ===
    echo.
    REM Définition des dossiers (relatifs au script)
    set SCRIPT_DIR=%~dp0
    set SOURCE=%SCRIPT_DIR%videos
    set DESTINATION=%SCRIPT_DIR%images
    set FPS=1
    echo Dossier source: %SOURCE%
    echo Dossier destination: %DESTINATION%
    echo.
    REM Vérification que ffmpeg est installé
    where ffmpeg >nul 2>nul
    if %ERRORLEVEL% NEQ 0 (
        echo ERREUR: ffmpeg n'est pas dans le PATH!
        echo Veuillez installer ffmpeg ou spécifier son chemin complet.
        pause
        exit /b 1
    )
    REM Vérification du dossier source
    if not exist "%SOURCE%" (
        echo ERREUR: Le dossier source n'existe pas!
        pause
        exit /b 1
    )
    REM Création du dossier destination (un seul dossier pour toutes les images)
    if not exist "%DESTINATION%" (
        mkdir "%DESTINATION%"
        echo Dossier destination créé.
    )
    echo Recherche de vidéos dans le dossier source...
    REM Comptage des fichiers MP4
    set COUNT=0
    for %%f in ("%SOURCE%\*.mp4") do set /a COUNT+=1
    if %COUNT% EQU 0 (
        echo Aucune vidéo MP4 trouvée!
        pause
        exit /b 0
    )
    echo %COUNT% vidéos trouvées. Début du traitement...
    echo.
    REM Traitement des vidéos
    for %%f in ("%SOURCE%\*.mp4") do (
        echo Traitement de: %%~nxf
    
        REM Conversion avec ffmpeg en utilisant le nom de la vidéo comme préfixe
        echo Conversion en cours...
    
        REM La ligne ci-dessous utilise le nom du fichier comme préfixe pour créer des noms uniques
        ffmpeg -i "%%f" -vf "fps=%FPS%" "%DESTINATION%\%%~nfimage%%04d.png"
    
        if %ERRORLEVEL% EQU 0 (
            echo Conversion terminée avec succès.
        ) else (
            echo ERREUR lors de la conversion!
        )
        echo.
    )
    echo === TRAITEMENT TERMINÉ ===
    pause
    ```
    

The code read every videos within the videos folder and thanks to ffmpeg treatment, convert every frames into images. You may modify the frame number or folders if needed (ex.set FPS=1).

**Core Functionality:**

- **Batch Processing**: Converts all MP4 videos from a designated 'videos' folder to PNG images
- **Consistent Sampling**: Extracts 1 frame per second (FPS=1) from each video for uniform temporal distribution
- **Organized Output**: Saves all images in a centralized 'images' folder with systematic naming conventions
- **Conflict Prevention**: Generates unique filenames using video name prefixes to avoid overwrites

**Folder Structure:**

- **Source**: `./videos/` (directory containing MP4 files for processing)
- **Destination**: `./images/` (centralized output directory for all extracted frames)

This automation significantly reduces manual effort while ensuring consistent frame extraction across multiple video sources. 

---

### BackgroundChanger

**This feature is experimental and need verification after treatment.**

**Overview**

The `background_remover.py` script is designed to **automatically remove backgrounds from images** and replace them with solid color backgrounds. It can process individual images or entire directories in batch mode.

**Source**: `CTX-JG\Python\YOLO\tools\background_changer`

**Problem Context:**

In computer vision and machine learning projects, **background variation** can significantly impact model performance. Original images often contain **cluttered or distracting backgrounds** that can confuse object detection models. Additionally, when creating **synthetic datasets** or performing **data augmentation**, you need background variation so the model is suited to any environment.

This script is particularly useful for **data augmentation**, **creating clean training datasets**, **product photography**, or when you need to **standardize image backgrounds** across a dataset. It's commonly used in **e-commerce**, **object detection**, and **image classification** projects where background consistency is important.

- **Code**
    
    ```python
    import os
    import random
    from rembg import remove
    from PIL import Image
    
    def print_usage():
        """Print usage instructions for the background changer tool"""
        print("=" * 60)
        print("  BACKGROUND CHANGER TOOL")
        print("=" * 60)
        print("This tool removes backgrounds from images and replaces them with solid colors.")
        print()
        print(" DEFAULT DIRECTORIES:")
        print("   • Input:  'data' folder (place your images here)")
        print("   • Output: 'output_directory' folder (processed images will be saved here)")
        print()
        print(" BACKGROUND OPTIONS:")
        print("   • Random colors (default)")
        print("   • Specific color (RGB values)")
        print("   • Predefined color palette")
        print()
        print(" USAGE EXAMPLES:")
        print("   1. Batch process all images in 'data' folder:")
        print("      batch_process_images()")
        print()
        print("   2. Process single image:")
        print("      change_background('path/to/image.jpg')")
        print()
        print("   3. Use specific background color:")
        print("      change_background('image.jpg', specific_color=(255, 0, 0))  # Red")
        print()
        print("CUSTOM USAGE:")
        print("   from background_changer import BackgroundChanger")
        print("   changer = BackgroundChanger('data', 'output_directory')")
        print("   results = changer.batch_process()")
        print()
        print("🔧 SUPPORTED FORMATS: .png, .jpg, .jpeg")
        print("=" * 60)
    
    class BackgroundChanger:
        """Remove and replace image backgrounds with solid colors"""
        
        def __init__(self, input_dir="data", output_dir="output_directory", random_colors=True, specific_color=None):
            self.input_dir = input_dir
            self.output_dir = output_dir
            self.random_colors = random_colors
            self.specific_color = specific_color
            self.predefined_colors = [
                (0, 0, 0),        # Black
                (128, 128, 128),  # Gray
                (165, 42, 42),    # Brown
                (0, 0, 128),      # Navy
                (0, 128, 0),      # Green
                (128, 0, 0),      # Maroon
                (128, 0, 128),    # Purple
                (255, 255, 255),  # White
            ]
            
        def change_single_background(self, input_path, random_color=True, specific_color=None):
            """
            Remove the background of an image and replace it with a random or specific color
            
            Args:
                input_path (str): Path to the input image
                random_color (bool): Whether to use a random color for the background
                specific_color (tuple, optional): RGB tuple for specific color (e.g., (0,0,0) for black)
            
            Returns:
                str: Path to the output image
            """
            os.makedirs(self.output_dir, exist_ok=True)
            
            # Generate output path
            filename = os.path.basename(input_path)
            base_name, ext = os.path.splitext(filename)
            output_path = os.path.join(self.output_dir, f"{base_name}_new_bg{ext}")
            
            # Open the image
            input_img = Image.open(input_path)
            
            # Convert to RGBA if not already
            if input_img.mode != 'RGBA':
                input_img = input_img.convert('RGBA')
            
            # Remove the background
            output_img = remove(input_img)
            
            # Define background color
            if random_color:
                # Generate random background color
                bg_color = (
                    random.randint(0, 255),  # R
                    random.randint(0, 255),  # G
                    random.randint(0, 255),  # B
                    255  # Alpha (fully opaque)
                )
            else:
                # Use specific color or default to black
                if specific_color:
                    bg_color = specific_color + (255,)  # Add alpha channel
                else:
                    bg_color = (0, 0, 0, 255)  # Black background
            
            # Create a new image with the background color
            bg_img = Image.new('RGBA', input_img.size, bg_color)
            
            # Composite the foreground onto the background
            final_img = Image.alpha_composite(bg_img, output_img)
            
            # Save the result
            final_img.save(output_path)
            
            return output_path
        
        def get_image_files(self):
            """Get list of image files from input directory."""
            if not os.path.exists(self.input_dir):
                raise FileNotFoundError(f"Input directory not found: {self.input_dir}")
                
            image_files = [f for f in os.listdir(self.input_dir) 
                          if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
            return image_files
        
        def select_background_color(self):
            """Select a background color based on configuration."""
            if self.random_colors:
                if random.random() < 0.5:  # 50% chance of using a predefined color
                    return random.choice(self.predefined_colors)
                else:  # 50% chance of using a totally random color
                    return (
                        random.randint(0, 255),
                        random.randint(0, 255),
                        random.randint(0, 255)
                    )
            else:
                return self.specific_color
        
        def batch_process(self):
            """
            Process all images in the input directory
            
            Returns:
                dict: Processing results including file counts and paths
            """
            print("🖼️  Background Changer Processing")
            
            # Setup output directory
            os.makedirs(self.output_dir, exist_ok=True)
            
            # Get image files
            try:
                image_files = self.get_image_files()
            except FileNotFoundError as e:
                print(f" {e}")
                return None
                
            if not image_files:
                print(f" No image files found in {self.input_dir}")
                return None
            
            print(f" Found {len(image_files)} images in {self.input_dir}")
            print(f" Background mode: {'Random colors' if self.random_colors else f'Specific color {self.specific_color}'}")
            
            processed_files = []
            failed_files = []
            
            for filename in image_files:
                try:
                    input_path = os.path.join(self.input_dir, filename)
                    
                    # Select background color
                    if self.random_colors:
                        output_path = self.change_single_background(input_path, random_color=True)
                    else:
                        output_path = self.change_single_background(input_path, random_color=False, specific_color=self.specific_color)
                    
                    processed_files.append(output_path)
                    print(f" Processed: {filename} -> {os.path.basename(output_path)}")
                    
                except Exception as e:
                    print(f" Error processing {filename}: {e}")
                    failed_files.append(filename)
            
            # Results
            print(f"\n BACKGROUND PROCESSING COMPLETE")
            print(f"   Processed: {len(processed_files)}/{len(image_files)} images")
            print(f"    Output directory: {self.output_dir}")
            
            if failed_files:
                print(f"     Failed: {len(failed_files)} images")
                for img in failed_files:
                    print(f"      • {img}")
            
            return {
                'processed_files': len(processed_files),
                'total_files': len(image_files),
                'failed_files': failed_files,
                'output_paths': processed_files,
                'output_directory': self.output_dir
            }
    
    def main():
        """Main execution function"""
        print_usage()
        
        # Check if 'data' directory exists
        if os.path.exists('data'):
            print(" Found 'data' directory. Processing images...")
            changer = BackgroundChanger()
            results = changer.batch_process()
            if results:
                print(f" Successfully processed {results['processed_files']} images!")
            return results
        else:
            print("  'data' directory not found.")
            print("   Creating 'data' directory - please add your images there and run again.")
            os.makedirs('data', exist_ok=True)
            return None
    
    if __name__ == "__main__":
        main()
    ```
    

**Libraries**

- The [`rembg`](https://github.com/danielgatis/rembg) library provides AI-powered background removal capabilities using pre-trained deep learning models.
- The [`PIL`](https://pillow.readthedocs.io/) (Python Imaging Library/Pillow) handles image manipulation operations like opening, converting, and compositing images.
- The [`random`](https://docs.python.org/3/library/random.html) module generates random colors for background replacement.
- The [`os`](https://docs.python.org/3/library/os.html) module handles **file system operations** including directory creation, path manipulation, and file existence checking across different operating systems.

**How to use the code:**

- Place your images in the `python\yolo\tools\background_changer\data` folder.
- Run the script: `python background_remover.py`
- Check the `output_directory/` folder for processed images with new backgrounds
- For specific background color: `BackgroundChanger(specific_color=(255, 0, 0)).batch_process()` (red background)

**Detailed Functionality:**

Example: For an image `product.jpg` containing a phone on a white background, the script removes the white background and creates `product_new_bg.jpg` with a random colored background (e.g., blue, green, or any RGB combination).

- **BackgroundChanger**: Main class that encapsulates all background processing functionality with configurable options for input/output directories and color selection strategies.
- **change_single_background()**: Core processing function that removes background from individual images using AI and replaces it with solid colors.
- **batch_process()**: Orchestrates processing of entire directories.

The script automatically preserves the **foreground object** while completely replacing the background.

---

## Python : Computer Vision

### Introduction

**YOLO** is an **AI powered tool** able to recognize objects within an image, it ****uses a **classifier** to detect an object and evaluate its location and size to detect it. There is a tutorial about installing yolo here : 

I recommend following the tutorial as it helps understand how to use **labelimg** and how to train YOLO.

YOLO has been used for detecting tools from the custom dataset, after collecting data a labeling phase is necessary to annotate objects.

The traditional labeling process poses several major challenges. First, it is extremely **time-consuming**, particularly when processing thousands of images containing multiple tools in various configurations. Human annotators must maintain consistency in their annotations while managing complex cases such as partially occluded tools, overlaps, or variations in lighting and viewing angles. This manual approach is also **prone to errors** and presents significant limitations in terms of scalability.
To accelerate this critical process, several specialized tools have been developed and integrated into the workflow.

---

### Main

**Overview**

The `main.py` file serves as a **comprehensive command center** for all YOLO-related operations in the project. It provides both an **interactive menu interface** and **command-line functionality** to manage the entire YOLO workflow from data preparation to model deployment. Every functionalities regarding YOLO is accessible through this function.

**YOLOProjectManager** is the main orchestrator class that encapsulates all YOLO operations:

- **Auto-labeling**: Automatically generate annotations using existing YOLO models.
- **Auto-class-format**: Allow adding or fixing annotation formats for existing or new classes.
- **Background changer**: Expand training datasets with a background modifier system.
- **Data Augmentation**: Expand training datasets with synthetic variations from `albumentation`.
- **Data distribution**: Automatic data distribution for yolo training.
- **Model Training**: Train custom YOLO models on prepared datasets.
- **Model Validation**: Evaluate model performance on validation sets.
- **Model Export**: Convert models to ONNX format.
- **Code**
    
    ```python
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
    ```
    

---

### Automatic class formatting

**Overview**

The `auto_class_format.py` script(`python\yolo\tools\auto_class_format`) is designed to **automatically correct class indices in YOLO annotation files** when there's a discrepancy between two class definition files. It also permits **adding new classes** to the system.

**Problem Context:**

In YOLO projects, each detected **class** is represented by a **numerical index** in annotation files. Sometimes, these indices don't match between the reference file (classes.txt) and a new format file (classestoformat.txt), creating inconsistencies that can compromise model training. For instance, when implementing new classes, you may want to keep old classes within the former classes.txt file when training your model.

This script is particularly useful when **merging datasets** annotated with different class numbering conventions, **add new classes** to existing datasets or when **migrating** between different versions of a YOLO project where the class order has been modified. It automates a task that would otherwise be very tedious to perform manually on hundreds or thousands of annotation files.

- **Code**
    
    ```python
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
            
            for idx, class_name in enumerate(format_classes):
                if class_name in reference_classes:
                    mapping[idx] = reference_classes.index(class_name)
                else:
                    reference_classes.append(class_name)
                    new_classes_added.append(class_name)
                    mapping[idx] = len(reference_classes) - 1
                    print(f"New class '{class_name}' added at index {len(reference_classes) - 1}")
            
            # Always save updated reference classes to output directory
            new_reference_path = os.path.join(self.output_dir, 'new_reference_classes.txt')
            self.save_reference_classes(reference_classes, new_reference_path)
            if new_classes_added:
                print(f"New classes added: {new_classes_added}")
            print(f"✓ Saved updated classes to: new_reference_classes.txt")
            
            return mapping
    
        def process_annotation_file(self, file_path, class_mapping):
            """Process annotation file and copy corresponding image."""
            # Correct annotations
            with open(file_path, 'r', encoding='utf-8') as f:
                lines = []
                for line in f:
                    if not line.strip():
                        lines.append(line)
                        continue
                    parts = line.strip().split()
                    try:
                        class_idx = int(parts[0])
                        if class_idx in class_mapping:
                            parts[0] = str(class_mapping[class_idx])
                        else:
                            print(f"Warning: Class {class_idx} not found in mapping")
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
    ```
    
- **Libraries**
    - The [`glob`](https://docs.python.org/3/library/glob.html#module-glob) module finds all the pathnames matching a specified pattern according to the rules used by the Unix shell, although results are returned in arbitrary order.
        
        The [`glob`](https://docs.python.org/3/library/glob.html#module-glob) module defines the following functions:
        
        glob.**glob**(*pathname*, ***, *root_dir=None*, *dir_fd=None*, *recursive=False*, *include_hidden=False*)
        
        I used glob to find every annotation text files (except classes.txt file) in the data folder.
        
    - The [`shutil`](https://docs.python.org/3/library/shutil.html#module-shutil) module offers a number of high-level operations on files and collections of files. In particular, functions are provided which support file copying and removal. For operations on individual files, see also the [`os`](https://docs.python.org/3/library/os.html#module-os) module. I used this library to copy my images into the ouput directory.
        
        shutil.copy2(img_path, output_dir)
        

**How to use the code:**

- Place your new labels into the data folder (`python\yolo\tools\auto_class_format\data`) with the new **classes.txt** file.
- Make sure to have the same classes name as the **reference_classes.txt** file for existing classes. If a new class is added, just make sure you have a different class name.
- You can either use the [`main.py`](http://main.py) script located into the yolo folder and select the class format option or launch the `auto_class_format.py` script with python.
- If a new class is added, a new new_reference_classes.txt file will be created with existing classes and the new class(es).
- Copy the new data files from annotation_results !
- For custom settings: `YoloAnnotationCorrector('custom_ref.txt', 'custom_data', 'custom_output')`

**Detailed Functionality:**

Example: if "hammer" is at index 2 in classestoformat.txt but at index 5 in classes.txt, the mapping will be {2: 5}. The script also adds a new class to the system if it does not exist before.

- **YoloAnnotationCorrector**: Main class that orchestrates the entire correction workflow.
- **create_class_mapping()**: Core logic that analyzes two class systems and creates the transformation rules. Automatically handles new class addition.
- **process_annotation_file()**: Applies the mapping transformations to individual annotation files while preserving file structure and copying corresponding images to maintain data integrity.
- **validate_files()**: Ensures all required files exist before processing begins.
- **run()**: Executes the complete pipeline.

---

### Automatic labeling

**Overview**

The `auto_labeling.py` script (`python\yolo\tools\auto_labeling`) is designed to **automatically generate YOLO annotation files** using a pre-trained model. It processes images in bulk and creates both annotation files and visualization images for debugging purposes.
**Problem Context:**

In YOLO projects, **manual annotation** of images is extremely time-consuming. When you have hundreds or thousands of images to annotate, doing it manually becomes impractical. This script leverages a **trained model** (a teacher model larger than models in production) to automatically detect objects and generate annotation files.

This script is particularly useful for **data augmentation** when you have a **teacher model** that can help annotate new similar data. It's commonly used in **semi-supervised learning** where you use a trained model to label unlabeled data, then potentially refine those labels manually. However, to use this feature you need an **already trained model** able to recognize your classes.

- **Code**
    
    ```python
    import os
    import cv2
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
        print("  labeler = YoloAutoLabeler('teacher_model.pt', 'images', confidence=0.5)")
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
                     output_folder="results/annotations", viz_folder="results/visualizations", 
                     confidence=0.5, enable_visualization=True):
            self.model_path = model_path
            self.input_folder = input_folder
            self.output_folder = output_folder
            self.viz_folder = viz_folder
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
    ```
    
- **Libraries**
    - The [`tqdm`](https://tqdm.github.io/)library provides progress bars for loops, making it easy to track processing progress. It allows coding in style !
    - The [`ultralytics`](https://docs.ultralytics.com/)library provides the YOLO implementation for object detection. The YOLO class loads pre-trained models and performs inference on images.
    - The [`cv2`](https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html) (OpenCV) module handles image processing operations like reading images, getting dimensions, and color space conversion.

**How to use the code:**

- Place your images in the `python\yolo\tools\auto_labeling/images` folder.
- Ensure you have a trained YOLOv9 model named `teacher_model.pt` in the same directory.
- Run the script: `python auto_labeling.py`.
- Check the `results/annotations/` folder for generated YOLO annotation files (.txt).
- Check the `results/visualizations/` folder for debug images with bounding boxes drawn.
- For custom settings: `YoloAutoLabeler('custom_model.pt', 'custom_images', confidence=0.7)`

**Detailed Functionality:**

Example: For an image `photo1.jpg` containing a car, the model detects it and creates `photo1.txt` with format: `2 0.5 0.3 0.4 0.6` (class_id=2, center_x=0.5, center_y=0.3, width=0.4, height=0.6), plus a visualization `debug_photo1.jpg` showing the detection box.

- **YoloAutoLabeler**: Main class that orchestrates the entire auto-labeling workflow. Manages model loading, file processing and output generation.
- **load_model()**: Loads and validates the YOLO model file.
- **process_single_image()**: Core function that performs detection on individual images, converts coordinates from pixel format to normalized YOLO format, and handles annotation file creation.
- **run()**: Executes the complete pipeline.

The script automatically converts detection results from the model's native format (pixel coordinates) to **YOLO format** (normalized coordinates).

---

### Albumentation

**Overview**
The `albumentation_process.py` script(`python\yolo\tools\albumentation`) is designed to **automatically augment YOLO datasets** using advanced image transformations while preserving bounding box annotations. It's specifically optimized for **retail tool and brand detection** in commercial environments.

**Problem Context:**

Real-world conditions vary significantly - different lighting, viewing angles, camera positions, and environmental factors can dramatically impact detection accuracy.

This script is particularly useful for **retail environments** where lighting conditions change throughout the day, customers view products from various angles, and you need to detect tools and branded items consistently. It's commonly used for **data augmentation**, **improving model robustness**, **simulating real-world conditions**, and **expanding small datasets** without manual annotation work.

- **Code**
    
    ```python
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
    ```
    
- **Libraries**
    - The [`albumentations`](https://albumentations.ai/) library provides fast and flexible image augmentation with automatic bounding box transformation support. It allows new transformations in images with **YOLO compatibility** to not only perform image transformation but also to **automatically modify bounding box coordinates** depending on new object positions. This ensures that when an image is rotated, scaled, or flipped, the corresponding annotations are correctly updated to match the new object locations.
    - The [`matplotlib`](https://matplotlib.org/) library creates side-by-side visualization comparisons showing original vs augmented images with bounding boxes.
    - The [`tqdm`](https://tqdm.github.io/) provides progress bars for batch processing operations.
    - The [`cv2`](https://docs.opencv.org/4.x/) (OpenCV) handles image I/O operations and color space conversions for processing.

**How to use the code:**

- Place your YOLO dataset in the `python\yolo\tools\albumentation\ data` folder (images + .txt annotation files + classes.txt)
- Run the script: `python albumentation_process.py` or use [`main.py`](http://main.py) with the albumentation option.
- Check `results/albumentation_results/` for augmented images and annotations
- Check `results/visualizations/` for before/after comparison images
- For custom settings: `YoloDataAugmenter('custom_data', 'custom_output', aug_count=5)`

**Detailed Functionality:**

Example: For an image `drill.jpg` with bounding box annotations, the script creates 3 variations like `drill_aug_0.jpg`, `drill_aug_1.jpg`, `drill_aug_2.jpg` with corresponding `.txt` files. Each variation simulates different retail conditions - LED lighting, customer viewing angles, slight rotations - while preserving the drill's detectability and brand visibility.

- **YoloDataAugmenter**: Main class that orchestrates the entire augmentation pipeline, handles file management, and coordinates all operations.
- **_create_retail_pipeline()**: Defines augmentation strategy specifically optimized for retail environments, balancing realism with object detection requirements.
- **_convert_bbox()**: Handles conversion between YOLO format (normalized coordinates) and COCO format (pixel coordinates) required by Albumentations.
- **_create_visualization()**: Generates comparison images showing original and augmented versions side-by-side with bounding boxes drawn for quality verification.

The script **intelligently preserves object identity** while creating variations to adapt new condition in the industry.

---

### Training

**Introduction**

After creating a complete dataset and labeling your objects, the training phase is required to obtain your custom yolo model. 

The **training process** teaches the YOLO model to recognize your specific objects by learning from your annotated dataset. During training, the model analyzes images with their corresponding bounding box annotations, gradually learning to:

- **Identify object features** and patterns
- **Predict bounding box coordinates** with high precision
- **Classify objects** into the correct categories
- **Optimize detection confidence** scores

Training typically involves **transfer learning**, where you start with a pre-trained YOLO model and **fine-tune** it on your custom dataset. This approach significantly reduces training time and improves performance.

The end result is a **custom .pt model file** that can accurately detect your specific objects in new, unseen images with the precision and speed that YOLO is known for.

For further explanation about YOLO, I recommend checking the page 

- **Folder Structure**
    
    Before starting training, you must organize your data to have an efficient training. YOLO needs three different folders distributed in a specific way to minimize the loss function:
    
    - **train:** This folder contains the **majority of your dataset** (typically **70-80%** of all images). These are the images the model will actively learn from during training. The model analyzes these images and their annotations repeatedly across multiple epochs to understand object patterns, features, and relationships. A larger, diverse training set leads to better generalization and more robust object detection capabilities.
    - **val:** The validation folder holds **10-20%** of your dataset and serves as an **unbiased evaluation** during training. After each epoch, the model tests its performance on these unseen validation images to monitor progress and detect overfitting. The validation loss helps determine when to stop training and guides hyperparameter adjustments. This data is never used for actual learning, only for performance assessment.
    - **test:** Contains the remaining **10-15%** of images for **final model evaluation**. This dataset remains completely untouched during training and validation, providing an honest assessment of your model's real-world performance. Test data simulates how the model will perform on entirely new, unseen images in production environments.
    The `data_distribution.py` script is designed to **automatically organize YOLO datasets** into proper train/validation/test splits while handling both manually annotated and augmented data differently. It creates the standard YOLO directory structure and configuration files needed for training.
        
        **How to use the code:**
        
        - Place your manually annotated data in `data/` folder (images + .txt annotations)
        - Place your augmented data  (images + .txt annotations) in `augmented_data/` folder
        - Run the script: `python data_distribution.py` or select the data distribution option using `main.py`.
- **Inference**
Now that we have our annotated data and the data distribution is configured, it is time to run the inference for your new yolo model.
    
    The `run_inference.py` script is designed to **provide a command-line interface** for YOLO model operations including training, validation, and model export. It wraps the Ultralytics YOLO functionality with simplified parameter management and automatic device detection.
    
    - **Code**
        
        ```python
        import os
        import argparse
        import subprocess
        from pathlib import Path
        from typing import Dict, Optional
        import yaml
        import torch
        from ultralytics import YOLO
        
        class RunYOLO:
            """YOLO model manager for training, validation, and prediction."""
        
            def __init__(self, model_path: Optional[str] = None, data_yaml: Optional[str] = None):
                self.model_path = model_path or "yolov9t.pt"
                self.data_yaml = data_yaml or "training_data.yaml"
                self.model = None
                self.class_names = None
                self._load_model()
        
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
                      project: str = "runs/train", name: str = "exp", device: str = "auto"):
                """Train the YOLO model."""
                device = self._get_device(device)
                print(f"Training with {self.data_yaml} on {device}")
        
                args = {
                    'data': self.data_yaml, 'epochs': epochs, 'batch': batch_size,
                    'imgsz': imgsz, 'project': project, 'name': name, 'device': device
                }
        
                results = self.model.train(**args)
        
        # Load best model if available
                best_path = os.path.join(project, name, "weights", "best.pt")
                if os.path.exists(best_path):
                    self.model_path = best_path
                    self._load_model()
        
                return results
        
            def validate(self, data: Optional[str] = None, batch_size: int = 16):
                """Validate the model on a dataset."""
                data = data or self.data_yaml
                results = self.model.val(data=data, batch=batch_size)
                return results
        
            def export(self, format: str = "onnx", imgsz: int = 640):
                """Export the model to various formats."""
                exported_path = self.model.export(format=format, imgsz=imgsz)
                return exported_path
        
        ```
        
    - **Libraries**
        - The [`ultralytics`](https://docs.ultralytics.com/) library provides the **core YOLO functionality** for training, validation, and inference. It handles model loading, training loops, and result management.
        - The [`torch`](https://pytorch.org/docs/stable/index.html) (PyTorch) module enables **device detection and GPU availability checking** to automatically select optimal hardware for inference operations.
        - The [`argparse`](https://docs.python.org/3/library/argparse.html) module allows **command-line interfaces** with subcommands, argument validation, and automatic help generation for different operation modes.
        - The [`yaml`](https://pyyaml.org/) library handles **YOLO configuration file reading** for dataset paths, class names, and training parameters.
    
    **How to use the code:**
    
    - **Training**: `python run_inference.py train --model yolov8n.pt --data training_data.yaml --epochs 100`
    - **Validation**: `python run_inference.py val --model best.pt --data training_data.yaml`
    - **Export**: `python run_inference.py export --model best.pt --format onnx`
    - **Different formats**: Export to `onnx` for Unity.
    
    **Detailed Functionality:**
    
    Example: Running `python run_inference.py train --model yolov8n.pt --data training_data.yaml --epochs 50` automatically detects available GPU, loads the YOLOv8 nano model for fine tunning, trains for 50 epochs using the yaml configuration, saves checkpoints to `runs/train/exp/`, and automatically loads the best performing model weights.
    
    - **RunYOLO**: Main class that encapsulates all YOLO operations.
    - **train()**: Training function.
    - **validate()**: Model evaluation function that runs validation on specified datasets.
    - **export()**: Model conversion utility that transforms trained models into formats.
    - **parse_args()**: Command-line parser.
    - **main()**: CLI orchestrator that provides command interface application with usage examples.
    
    Once the inference finished, you can find results in the run/exp folder. Choose [best.pt](http://best.pt) model as it is the most performant model found during epochs and then, convert the model into onnx with the Export function.
    
    You now have your first custom model for production, you can import it in Unity to be able to run an inference using the VR headset.
    

 

---

### Evaluation

Each training used the same parameters and images for each feature:

- 150 epochs and
- 83 images per class.

This was an opportunity to test the ability of background changer and albumentation to improve model precision.

Ultralytics provides a feature to evaluate a model based on the test folder. The evaluation must be performed on images not used for training or validation, otherwise reliable results cannot be obtained.

![image.png](image%201.png)

The evaluation was based on a completely different dataset to verify whether the tools enable the system to adapt to different contexts. The training#1 sample was evaluated on the training#2 sample, both accessible in `inference/samples`.

The normalized confusion matrix analyzes the model by presenting for each class the probability of determining another class or the background. The ideal result would be a probability of 1 on the diagonal. The model without transformations struggles to distinguish the background from tools, particularly for heat guns, and shows confusion between classes (Makita confused with Metabo in 25% of cases).

**Background variation** produces a different background per image. By performing this process, the model trained on the first set more easily distinguishes the background from the object on the second dataset, with slight performance improvements for each class.

In my test configuration, **Albumentation** (three transformations per image) slightly improves heat guns but also degrades the screwdriver, while facilitating distinction between classes despite increased background/object confusion. The background transformations (grain, obstacles) chosen in my code are probably not optimized for real situations; increased lighting or blur variations could improve this confusion problem. It would also be possible to combine **background variation** and **Albumentation** to further reduce false results.

Creating a dataset without transformations remains the crucial step. Good foundations enable better results; transformations can make the model more robust but still require a solid base. Moreover, the choice of image processing must be thoughtful as it could be detrimental to model performance.

---

## Unity : VR/XR implementation

### Introduction

Unity is a **real-time development software** launched by Unity Technologies and designed for creating interactive experiences such as video games, simulations, and virtual/augmented reality applications. A tutorial about using Unity for the project is available at this page : 

Some features from this page will be reminded for the project implementation. Unity is used for the CTX project for every VR-XR development, this is the engine where every features from the project are developed.

### Project Architecture

This project is structured with three parts :

- Training environment using VR technologies where prototypes are implemented to describe the training idea.
- Detection system using XR technologies to detect objects within the area, this is where the artificial intelligence is deployed
- Pose estimation system using the detection system to scan objects and estimate their position and orientation in the real world for unity deployement.

![image.png](image%202.png)

---

### Meta Quest video stream

### **Introduction**

A tutorial about configuring the meta quest headset to gather its video stream is available on the Unity page, it explains every step to ask meta quest permissions for video treatment. 

**This feature is experimental and is likely to change**. Meta released a Github project that gives access to Meta Quest video stream through a WebCamTexture in Unity, the project is available through this link : https://github.com/oculus-samples/Unity-PassthroughCameraApiSamples

A Unity game object is available in every XR-based scene within the CTX project. It should be available in the hierarchy with the following components :

![image.png](image%203.png)

**Context**

The **WebcamTextureManager prefab** is responsible for managing **permissions** and **initializing** the webcam **camera**. This is thanks to this prefab that we are able to **access** the **Meta Quest video stream** for XR development. The video stream is available through a texture tied to one eye.

---

### Camera Permission

**Overview**

- The `PassthroughCameraPermissions.cs` script is designed to **manage camera permissions** for Meta XR applications in Unity, specifically handling both Android camera permissions and Meta's proprietary Horizon OS camera permissions required for passthrough camera functionality.
    - **Code**
        
        ```csharp
        // Copyright (c) Meta Platforms, Inc. and affiliates.
        
        using System.Collections.Generic;
        using System.Linq;
        using Meta.XR.Samples;
        using UnityEngine;
        #if UNITY_ANDROID
        using UnityEngine.Android;
        using PCD = PassthroughCameraSamples.PassthroughCameraDebugger;
        
        #endif
        
        namespace PassthroughCameraSamples
        {
            /// <summary>
            /// PLEASE NOTE: Unity doesn't support requesting multiple permissions at the same time with <see cref="Permission.RequestUserPermissions"/> on Android.
            /// This component is a sample and shouldn't be used simultaneously with other scripts that manage Android permissions.
            /// </summary>
            [MetaCodeSample("PassthroughCameraApiSamples-PassthroughCamera")]
            public class PassthroughCameraPermissions : MonoBehaviour
            {
                [SerializeField] public List<string> PermissionRequestsOnStartup = new() { OVRPermissionsRequester.ScenePermission };
        
                public static readonly string[] CameraPermissions =
                {
                    "android.permission.CAMERA",          // Required to use WebCamTexture object.
                    "horizonos.permission.HEADSET_CAMERA" // Required to access the Passthrough Camera API in Horizon OS v74 and above.
                };
        
                public static bool? HasCameraPermission { get; private set; }
                private static bool s_askedOnce;
        
        #if UNITY_ANDROID
                /// <summary>
                /// Request camera permission if the permission is not authorized by the user.
                /// </summary>
                public void AskCameraPermissions()
                {
                    if (s_askedOnce)
                    {
                        return;
                    }
                    s_askedOnce = true;
                    if (IsAllCameraPermissionsGranted())
                    {
                        HasCameraPermission = true;
                        PCD.DebugMessage(LogType.Log, "PCA: All camera permissions granted.");
                    }
                    else
                    {
                        PCD.DebugMessage(LogType.Log, "PCA: Requesting camera permissions.");
        
                        var callbacks = new PermissionCallbacks();
                        callbacks.PermissionDenied += PermissionCallbacksPermissionDenied;
                        callbacks.PermissionGranted += PermissionCallbacksPermissionGranted;
                        callbacks.PermissionDeniedAndDontAskAgain += PermissionCallbacksPermissionDenied;
        
                        // It's important to request all necessary permissions in one request because only one 'PermissionCallbacks' instance is supported at a time.
                        var allPermissions = CameraPermissions.Concat(PermissionRequestsOnStartup).ToArray();
                        Permission.RequestUserPermissions(allPermissions, callbacks);
                    }
                }
        
                /// <summary>
                /// Permission Granted callback
                /// </summary>
                /// <param name="permissionName"></param>
                private static void PermissionCallbacksPermissionGranted(string permissionName)
                {
                    PCD.DebugMessage(LogType.Log, $"PCA: Permission {permissionName} Granted");
        
                    // Only initialize the WebCamTexture object if both permissions are granted
                    if (IsAllCameraPermissionsGranted())
                    {
                        HasCameraPermission = true;
                    }
                }
        
                /// <summary>
                /// Permission Denied callback.
                /// </summary>
                /// <param name="permissionName"></param>
                private static void PermissionCallbacksPermissionDenied(string permissionName)
                {
                    PCD.DebugMessage(LogType.Warning, $"PCA: Permission {permissionName} Denied");
                    HasCameraPermission = false;
                    s_askedOnce = false;
                }
        
                private static bool IsAllCameraPermissionsGranted() => CameraPermissions.All(Permission.HasUserAuthorizedPermission);
        #endif
            }
        }
        
        ```
        
    - **Libraries**
        - The [`Meta.XR.Samples`](https://developer.oculus.com/documentation/unity/) provides **Meta XR SDK functionality** for Quest headset integration, including passthrough camera access and VR-specific features.
        - The [`UnityEngine.Android`](https://docs.unity3d.com/ScriptReference/Android.Permission.html) namespace handles **Android runtime permissions** including camera access.
        - The [`System.Linq`](https://docs.microsoft.com/en-us/dotnet/api/system.linq) library provides **functional programming methods** like `All()` and `Concat()` for efficient permission checking and array operations.
        - The [`UnityEngine`](https://docs.unity3d.com/ScriptReference/MonoBehaviour.html) core provides **MonoBehaviour base class** and component lifecycle management for Unity game objects and scene integration.

**Detailed Functionality:**

Example: When a Meta Quest application starts, calling `AskCameraPermissions()` checks if both `android.permission.CAMERA` and `horizonos.permission.HEADSET_CAMERA` are granted. If not, it displays the system permission dialog requesting both permissions simultaneously. Upon user approval, `HasCameraPermission` becomes `true`, enabling passthrough camera features. If denied, the flag becomes `false`, in this case, the user will have to reinstall the application as there is an issue with permissions.

- **PassthroughCameraPermissions**: Main component that orchestrates permission management.
- **AskCameraPermissions()**: Core permission request function that **checks current permission status** and initiates system permission dialogs if needed.
- **CameraPermissions**: Static array defining **both Android and Horizon OS camera permissions** required for complete passthrough functionality across different Meta Quest firmware versions.
- **PermissionCallbacks**: Event-driven permission response handling that **updates application state** based on user decisions.
- **IsAllCameraPermissionsGranted()**: Utility method using LINQ to **efficiently verify all required permissions** are granted before enabling camera-dependent features.

---

### WebcamTexture

**Overview**

The `WebCamTextureManager.cs` script is designed to **manage WebCamTexture instances** for Meta Quest passthrough cameras, handling initialization, permissions, resolution management, and camera lifecycle for XR applications requiring real-world camera access.

- **Code**
    
    ```csharp
    using System.Collections;
    using System.Linq;
    using Meta.XR.Samples;
    using UnityEngine;
    using UnityEngine.Assertions;
    
    namespace PassthroughCameraSamples
    {
        [MetaCodeSample("PassthroughCameraApiSamples-PassthroughCamera")]
        public class WebCamTextureManager : MonoBehaviour
        {
            [SerializeField] public PassthroughCameraEye Eye = PassthroughCameraEye.Left;
            [SerializeField] public Vector2Int RequestedResolution;
            [SerializeField] public PassthroughCameraPermissions CameraPermissions;
    
            public WebCamTexture WebCamTexture { get; private set; }
            private bool m_hasPermission;
    
            private void Awake()
            {
    // Ensure singleton behavior - only one instance allowed
                Assert.AreEqual(1, FindObjectsByType<WebCamTextureManager>().Length,
                    "Only one WebCamTextureManager instance allowed");
    #if UNITY_ANDROID
                CameraPermissions.AskCameraPermissions();
    #endif
            }
    
            private void OnEnable()
            {
    // Check device support
                if (!PassthroughCameraUtils.IsSupported)
                {
                    enabled = false;
                    return;
                }
    
    // Check permissions
                m_hasPermission = PassthroughCameraPermissions.HasCameraPermission == true;
                if (!m_hasPermission)
                {
                    PCD.DebugMessage(LogType.Error, "Waiting for camera permissions...");
                    return;
                }
    
                StartCoroutine(InitializeWebCamTexture());
            }
    
            private IEnumerator InitializeWebCamTexture()
            {
    #if !UNITY_6000_OR_NEWER
    // Unity 2022 crash prevention - wait one frame
                yield return new WaitForEndOfFrame();
    #endif
    
                while (true)
                {
                    var devices = WebCamTexture.devices;
                    if (PassthroughCameraUtils.CameraEyeToCameraIdMap.TryGetValue(Eye, out var cameraData))
                    {
                        var deviceName = devices[cameraData.index].name;
    
    // Handle resolution - use largest if not specified
                        if (RequestedResolution == Vector2Int.zero)
                        {
                            var largestResolution = PassthroughCameraUtils.GetOutputSizes(Eye)
                                .OrderBy(size => size.x * size.y).Last();
                            WebCamTexture = new WebCamTexture(deviceName, largestResolution.x, largestResolution.y);
                        }
                        else
                        {
                            WebCamTexture = new WebCamTexture(deviceName, RequestedResolution.x, RequestedResolution.y);
                        }
    
                        WebCamTexture.Play();
                        yield break;
                    }
                    yield return null;
                }
            }
        }
    
        public enum PassthroughCameraEye { Left, Right }
    }
    
    ```
    
- **Libraries**
    - The [`Meta.XR.Samples`](https://developer.oculus.com/documentation/unity/) provides **Meta Quest SDK functionality** for passthrough camera access, device detection, and VR-specific utilities including camera mapping and resolution management.
    - The [`UnityEngine`](https://docs.unity3d.com/ScriptReference/WebCamTexture.html) core provides **WebCamTexture functionality** for camera access, texture management, and Unity's component lifecycle including coroutines and MonoBehaviour.
    - The [`System.Collections`](https://docs.microsoft.com/en-us/dotnet/api/system.collections) and [`System.Linq`](https://docs.microsoft.com/en-us/dotnet/api/system.linq) provide **coroutine support** and **functional programming methods** for asynchronous initialization and resolution selection.
    - The [`UnityEngine.Assertions`](https://docs.unity3d.com/ScriptReference/Assertions.Assert.html) module provides **runtime validation** to ensure proper component usage and prevent multiple instances that could cause conflicts.

**How to use the code:**

- **Set resolution**: Configure `RequestedResolution` in Inspector, or leave at (0,0) for maximum resolution
- **Link permissions**: Assign a `PassthroughCameraPermissions` component to the `CameraPermissions` field
- **Single instance**: Ensure only one `WebCamTextureManager` exists in the scene (enforced automatically)
- **Platform requirement**: Script only functions on Meta Quest 3 devices with passthrough camera support (see Unity page)

**Detailed Functionality:**

Example: When enabled on a Meta Quest 3 device, the script checks for camera permissions, waits one frame (Unity 2022 crash prevention), identifies the left or right camera device, requests the available resolution, creates a `WebCamTexture` instance, starts the camera feed, and exposes the texture for use in materials, UI, or computer vision processing.

- **WebCamTextureManager**: Main orchestration component that manages **complete camera lifecycle** from permission verification through texture creation to cleanup.
- **InitializeWebCamTexture()**: Asynchronous initialization coroutine that handles **Unity version compatibility**, **device**, **resolution**, and **camera startup**.
- **PassthroughCameraEye**: Enumeration defining **left** or **right camera selection.**
- **Update()**: Permission monitoring loop that **automatically initializes camera** when permissions become available, enabling seamless user experience without requiring application restart.
- **Singleton enforcement**: Built-in validation ensuring **only one camera manager** exists to prevent device access conflicts.

---

### Inference Engine

### Introduction

**Inference Engine** (previously Sentis) ****is a runtime AI framework that allows executing machine learning models directly on Unity applications.

You can integrate **trained neural network models** into **Unity** using **Sentis** and execute them in **real-time**. Sentis leverages the end user's device processing power (GPU or CPU) and is compatible with all supported Unity runtime platforms.

It supports **ML frameworks** (**ONNX**) and optimizes models for performance on various platforms, including mobile, desktop, and XR. From any trained model, we are able to integrate a detection model directly into the Meta Quest headset by running the inference through the application.

A tutorial about **installing inference engine** is also available in the Unity page :

- In your unity project, go to *Window → Package Manager*.
    
    ![image.png](image%204.png)
    
- Click **+** and select **Install package by name…**
- Enter **com.unity.sentis** and press **install.**
    
    ![image.png](image%205.png)
    

The prefab responsible for the inference is called **SentisInferenceManager** :

![image.png](image%206.png)

![image.png](image%207.png)

**Context**
The **SentisInferenceManager** prefab handles inference management. It enables inference execution and displays bounding boxes around detected objects using the Meta Quest headset and webcam texture. Two C# scripts are used for this functionality, **Sentis Inference Run Manager** and **Sentis Inference UI Manager**. By default, the ONNX model for the CTX project is loaded in the sentis format.

**Important note :**  
To convert your ONNX model into a Sentis model, simply select your model in the **[Editor Only] Convert to Sentis** section and click the **Generate Yolo Sentis Model** button. This will enable you to use your model as input for inference. This output should be available in the `Assets/CTX/ObjectDetection/META_API_MultiObjectDetection/SentisInference/Model`

![image.png](image%208.png)

The inference is invoked from another prefab called **ObjectDetectionManager**, which executes the inference using **WebCamTexture** as input.

![image.png](image%209.png)

---

### Sentis Inference Run Manager

**Overview**
The `SentisInferenceRunManager.cs` script is designed to **manage AI inference operations** for real-time object detection in Meta XR applications, specifically handling **model execution**, **result processing**, and coordinate integration with **TCP communication** for detected objects using Unity Sentis and Meta Quest passthrough camera functionality. From this class, the headset process the yolo model on the WebCamTexture object and then deliver its output to other components.

- **Code**
    
    ```csharp
    using System;
    using System.Collections;
    using Meta.XR.Samples;
    using Unity.Sentis;
    using UnityEngine;
    
    namespace PassthroughCameraSamples.MultiObjectDetection
    {
        [MetaCodeSample("PassthroughCameraApiSamples-MultiObjectDetection")]
        public class SentisInferenceRunManager : MonoBehaviour
        {
            [Header("Sentis Model config")]
            [SerializeField] private Vector2Int m_inputSize = new(640, 640);
            [SerializeField] private BackendType m_backend = BackendType.CPU;
            [SerializeField] private Camera VRCamera;
            [SerializeField] private ModelAsset m_sentisModel;
            [SerializeField] private int m_layersPerFrame = 25;
            [SerializeField] private TextAsset m_labelsAsset;
    
            public bool IsModelLoaded { get; private set; } = false;
    
            [Header("UI display references")]
            [SerializeField] private SentisInferenceUiManager m_uiInference;
    
            [Header("TCP Frame Sender")]
            [SerializeField] private TCPFrameSender m_tcpFrameSender;
    
            [Header("[Editor Only] Convert to Sentis")]
            public ModelAsset OnnxModel;
            [SerializeField, Range(0, 1)] private float m_iouThreshold = 0.6f;
            [SerializeField, Range(0, 1)] private float m_scoreThreshold = 0.23f;
            [Space(40)]
    
            private Worker m_engine;
            private IEnumerator m_schedule;
            private bool m_started = false;
            private Tensor<float> m_input;
            private Model m_model;
            private int m_download_state = 0;
            private Tensor<float> m_output;
            private Tensor<int> m_labelIDs;
            private Tensor<float> m_pullOutput;
            private Tensor<int> m_pullLabelIDs;
            private bool m_isWaiting = false;
    
            // WebCamTexture reference for TCPFrameSender
            private Texture m_currentTargetTexture;
    
            private string[] m_labels;
    
            #region Unity Functions
            private IEnumerator Start()
            {
                yield return new WaitForSeconds(0.05f);
    
                // Label loading and model loading
                LoadLabels();
                m_uiInference.SetLabels(m_labelsAsset);
                LoadModel();
    
                // Initialize TCPFrameSendera
                if (m_tcpFrameSender == null)
                {
                    m_tcpFrameSender = GetComponent<TCPFrameSender>();
                    if (m_tcpFrameSender == null)
                    {
                        Debug.LogWarning("TCPFrameSender non trouvé. Ajoutez le composant TCPFrameSender à ce GameObject.");
                    }
                }
    
                // Configurate TCPFrameSender
                if (m_tcpFrameSender != null)
                {
                    m_tcpFrameSender.SetVRCamera(VRCamera);
                    m_tcpFrameSender.SetLabels(m_labels);
    
                    // Subscribe to burst events
                    m_tcpFrameSender.OnBurstStarted += OnBurstStarted;
                    m_tcpFrameSender.OnBurstCompleted += OnBurstCompleted;
                }
            }
    
            private void Update()
            {
                InferenceUpdate();
            }
    
            private void OnDestroy()
            {
                if (m_schedule != null)
                {
                    StopCoroutine(m_schedule);
                }
                m_input?.Dispose();
                m_engine?.Dispose();
    
                // unsubscribe from burst events
                if (m_tcpFrameSender != null)
                {
                    m_tcpFrameSender.OnBurstStarted -= OnBurstStarted;
                    m_tcpFrameSender.OnBurstCompleted -= OnBurstCompleted;
                }
            }
            #endregion
    
            #region Public Functions
            public void RunInference(Texture targetTexture)
            {
                m_currentTargetTexture = targetTexture;
    
                // Update TCPFrameSender with the current target texture
                if (m_tcpFrameSender != null && targetTexture != null)
                {
                    m_tcpFrameSender.UpdateCurrentFrame(targetTexture);
                }
    
                if (!m_started)
                {
                    m_input?.Dispose();
                    if (!targetTexture)
                    {
                        return;
                    }
    
                    m_uiInference.SetDetectionCapture(targetTexture);
                    m_input = TextureConverter.ToTensor(targetTexture, m_inputSize.x, m_inputSize.y, 3);
                    m_schedule = m_engine.ScheduleIterable(m_input);
                    m_download_state = 0;
                    m_started = true;
                }
            }
    
            public bool IsRunning()
            {
                return m_started;
            }
    
            public bool IsTCPConnected()
            {
                return m_tcpFrameSender != null && m_tcpFrameSender.isConnected;
            }
    
            public bool IsBurstActive()
            {
                return m_tcpFrameSender != null && m_tcpFrameSender.IsBurstActive();
            }
    
            public int GetRemainingBurstFrames()
            {
                return m_tcpFrameSender != null ? m_tcpFrameSender.GetRemainingBurstFrames() : 0;
            }
            #endregion
    
            #region Burst Event Handlers
            private void OnBurstStarted(int totalFrames)
            {
                Debug.Log($"[SentisInferenceRunManager] Burst démarré avec {totalFrames} frames");
            }
    
            private void OnBurstCompleted()
            {
                Debug.Log("[SentisInferenceRunManager] Burst terminé");
            }
            #endregion
    
            #region Inference Functions
            private void LoadLabels()
            {
                if (m_labelsAsset != null)
                {
                    string[] lines = m_labelsAsset.text.Split('\n');
                    m_labels = new string[lines.Length];
                    for (int i = 0; i < lines.Length; i++)
                    {
                        m_labels[i] = lines[i].Trim();
                    }
                    Debug.Log($"Chargé {m_labels.Length} labels");
                }
            }
    
            private void LoadModel()
            {
                var model = ModelLoader.Load(m_sentisModel);
                Debug.Log($"Sentis model loaded correctly with iouThreshold: {m_iouThreshold} and scoreThreshold: {m_scoreThreshold}");
                m_engine = new Worker(model, m_backend);
                var input = TextureConverter.ToTensor(new Texture2D(m_inputSize.x, m_inputSize.y), m_inputSize.x, m_inputSize.y, 3);
                m_engine.Schedule(input);
                IsModelLoaded = true;
            }
    
            private void InferenceUpdate()
            {
                if (m_started)
                {
                    try
                    {
                        if (m_download_state == 0)
                        {
                            var it = 0;
                            while (m_schedule.MoveNext())
                            {
                                if (++it % m_layersPerFrame == 0)
                                    return;
                            }
                            m_download_state = 1;
                        }
                        else
                        {
                            GetInferencesResults();
                        }
                    }
                    catch (Exception e)
                    {
                        Debug.LogError($"Sentis error: {e.Message}");
                    }
                }
            }
    
            private void PollRequestOuput()
            {
                m_pullOutput = m_engine.PeekOutput(0) as Tensor<float>;
                if (m_pullOutput.dataOnBackend != null)
                {
                    m_pullOutput.ReadbackRequest();
                    m_isWaiting = true;
                }
                else
                {
                    Debug.LogError("Sentis: No data output m_output");
                    m_download_state = 4;
                }
            }
    
            private void PollRequestLabelIDs()
            {
                m_pullLabelIDs = m_engine.PeekOutput(1) as Tensor<int>;
                if (m_pullLabelIDs.dataOnBackend != null)
                {
                    m_pullLabelIDs.ReadbackRequest();
                    m_isWaiting = true;
                }
                else
                {
                    Debug.LogError("Sentis: No data output m_labelIDs");
                    m_download_state = 4;
                }
            }
    
            private void GetInferencesResults()
            {
                switch (m_download_state)
                {
                    case 1:
                        if (!m_isWaiting)
                        {
                            PollRequestOuput();
                        }
                        else
                        {
                            if (m_pullOutput.IsReadbackRequestDone())
                            {
                                m_output = m_pullOutput.ReadbackAndClone();
                                m_isWaiting = false;
    
                                if (m_output.shape[0] > 0)
                                {
                                    Debug.Log("Sentis: m_output ready");
                                    m_download_state = 2;
                                }
                                else
                                {
                                    Debug.LogError("Sentis: m_output empty");
                                    m_download_state = 4;
                                }
                            }
                        }
                        break;
                    case 2:
                        if (!m_isWaiting)
                        {
                            PollRequestLabelIDs();
                        }
                        else
                        {
                            if (m_pullLabelIDs.IsReadbackRequestDone())
                            {
                                m_labelIDs = m_pullLabelIDs.ReadbackAndClone();
                                m_isWaiting = false;
    
                                if (m_labelIDs.shape[0] > 0)
                                {
                                    Debug.Log("Sentis: m_labelIDs ready");
                                    m_download_state = 3;
                                }
                                else
                                {
                                    Debug.LogError("Sentis: m_labelIDs empty");
                                    m_download_state = 4;
                                }
                            }
                        }
                        break;
                    case 3:
                        // Update bouding boxes in TCPFrameSender and UI
                        if (m_tcpFrameSender != null)
                        {
                            m_tcpFrameSender.UpdateBoundingBoxes(m_output, m_labelIDs, m_inputSize.x, m_inputSize.y);
                        }
    
                        m_uiInference.DrawUIBoxes(m_output, m_labelIDs, m_inputSize.x, m_inputSize.y);
                        m_download_state = 5;
                        break;
                    case 4:
                        m_uiInference.OnObjectDetectionError();
                        m_download_state = 5;
                        break;
                    case 5:
                        m_download_state++;
                        m_started = false;
                        m_output?.Dispose();
                        m_labelIDs?.Dispose();
                        break;
                }
            }
            #endregion
        }
    }
    ```
    
- **Libraries**
    - The [`Unity.Sentis`](https://docs.unity3d.com/Packages/com.unity.sentis@latest/) provides **machine learning inference capabilities** for running AI models directly in Unity, enabling real-time object detection with optimized tensor operations and GPU acceleration.
    - The [`Meta.XR.Samples`](https://developer.oculus.com/documentation/unity/) delivers **Meta XR SDK functionality** for Quest headset integration, including passthrough camera access and VR-specific features for mixed reality applications.
    - The [`System.Collections`](https://docs.microsoft.com/en-us/dotnet/api/system.collections) namespace provides **coroutine support** through IEnumerator for asynchronous model execution and frame-distributed inference processing.
    - The [`UnityEngine`](https://docs.unity3d.com/ScriptReference/MonoBehaviour.html) core supplies **MonoBehaviour base class** and component lifecycle management for Unity game objects, texture handling, and scene integration.

**Detailed Functionality:**

Example: When passthrough camera texture is received, calling `RunInference(targetTexture)` converts the texture to a Sentis tensor, schedules model execution across multiple frames to maintain VR performance, then processes detection results through a state machine. The inference pipeline extracts bounding box coordinates and object labels, updating both the UI visualization and TCP communication system for external data transmission.

- **SentisInferenceRunManager**: Main component that **orchestrates the complete inference pipeline** from texture input to result visualization and TCP communication.
- **RunInference()**: Core inference execution function that **converts camera textures to tensors** and initiates the asynchronous model processing workflow with frame-distributed computation.
- **InferenceUpdate()**: State machine controller that **manages inference execution phases** including model scheduling, output polling, and result extraction across multiple Update() cycles.
- **GetInferencesResults()**: Multi-stage result processor that **handles asynchronous tensor readback** and coordinates data flow between **Sentis output**, **UI visualization**, and **TCP transmission systems**. The results are retrieved layer by layer for computing issues.
- **LoadModel()**: Initialization function that **prepares the Sentis Worker** with the specified AI model and backend configuration for optimized inference performance on the target platform.
- **TCP Integration**: Bidirectional communication system that **transmits detection data** and receives burst capture commands, enabling external applications to collect annotated object detection datasets from the Meta Quest.

---

### Sentis Inference UI Manager

**Overview**

The `SentisInferenceUiManager.cs` script is designed to **manage bounding box visualization and interaction** for object detection in Meta XR applications, specifically handling UI rendering, user interaction with detected objects, and coordinate transformation between 2D screen space and 3D world space using Meta Quest passthrough camera functionality.

- **Code**
    
    ```csharp
    // Copyright (c) Meta Platforms, Inc. and affiliates.
    
    using System.Collections.Generic;
    using Meta.XR.Samples;
    using Oculus.Interaction.Surfaces;
    using Unity.Sentis;
    using UnityEngine;
    using UnityEngine.Events;
    using UnityEngine.UI;
    using UnityEngine.EventSystems;
    
    namespace PassthroughCameraSamples.MultiObjectDetection
    {
        [MetaCodeSample("PassthroughCameraApiSamples-MultiObjectDetection")]
        public class SentisInferenceUiManager : MonoBehaviour
        {
            [Header("Placement configureation")]
            [SerializeField] private EnvironmentRayCastSampleManager m_environmentRaycast;
            [SerializeField] private WebCamTextureManager m_webCamTextureManager;
            private PassthroughCameraEye CameraEye => m_webCamTextureManager.Eye;
    
            [Header("UI display references")]
            [SerializeField] private SentisObjectDetectedUiManager m_detectionCanvas;
            [SerializeField] private RawImage m_displayImage;
            [SerializeField] private Sprite m_boxTexture;
            [SerializeField] private Color m_boxColor;
            [SerializeField] private Font m_font;
            [SerializeField] private Color m_fontColor;
            [SerializeField] private int m_fontSize = 80;
            [Space(10)]
    
            [Header("Interactive Bounding Box Settings")]
            [SerializeField] private Color m_boxHoverColor = Color.cyan;
            [SerializeField] private Color m_boxPressedColor = Color.green;
            [SerializeField] private Color m_interactedBoxColor = Color.yellow;
            [SerializeField] private float m_interactionDepth = 0.01f; 
            [Space(10)]
    
            [Header("DetectedObjectToSceneManager")]
            [SerializeField] private ObjectInstantiationManager detectedObjectToSceneManager;
    
            [Header("Detection configuration")]
            [SerializeField] private DetectionManager m_detectionManager;
    
            public UnityEvent<int> OnObjectsDetected;
            public UnityEvent<BoundingBox, int> OnBoundingBoxInteracted;
    
            public List<BoundingBox> BoxDrawn = new();
    
            private string[] m_labels;
            private List<GameObject> m_boxPool = new();
            private Transform m_displayLocation;
    
            // Store interaction states of bounding boxes (by stable ID)
            private Dictionary<int, bool> m_boxInteractionStates = new Dictionary<int, bool>();
    
            // Dictonary to map class names to stable IDs
            private Dictionary<string, int> m_classToStableId = new Dictionary<string, int>();
            private int m_nextStableId = 0;
    
            // Dictonary to map stable IDs to GameObjects
            private Dictionary<int, GameObject> m_stableIdToGameObject = new Dictionary<int, GameObject>();
    
            //bounding box data
            public struct BoundingBox
            {
                public float CenterX;
                public float CenterY;
                public float Width;
                public float Height;
                public string Label;
                public Vector3? WorldPos;
                public string ClassName;
                public bool IsInteracted;
                public int StableId;
            }
    
            #region Unity Functions
            private void Start()
            {
                m_displayLocation = m_displayImage.transform;
            }
            #endregion
    
            #region Stable ID Management
            /// <summary>
            /// Get a stable ID for a given class name.
            /// </summary>
            /// <param name="className">Class name</param>
            /// <returns>stable ID</returns>
            private int GetStableIdForClass(string className)
            {
                if (!m_classToStableId.ContainsKey(className))
                {
                    m_classToStableId[className] = m_nextStableId++;
                }
                return m_classToStableId[className];
            }
    
            public void ResetStableIds()
            {
                m_classToStableId.Clear();
                m_nextStableId = 0;
                m_stableIdToGameObject.Clear();
            }
            #endregion
    
            #region Detection Functions
            public void OnObjectDetectionError()
            {
                // Clear current boxes
                ClearAnnotations();
    
                OnObjectsDetected?.Invoke(0);
            }
            #endregion
    
            #region Interaction Functions
            /// <summary>
            /// Vérifie si une bounding box a été interagie (par ID stable)
            /// </summary>
            /// <param name="stableId">ID stable de la bounding box</param>
            /// <returns>True si interagie, false sinon</returns>
            public bool IsBoundingBoxInteracted(int stableId)
            {
                return m_boxInteractionStates.ContainsKey(stableId) && m_boxInteractionStates[stableId];
            }
    
            /// <summary>
            /// Définit l'état d'interaction d'une bounding box (par ID stable)
            /// </summary>
            /// <param name="stableId">ID stable de la bounding box</param>
            /// <param name="interacted">État d'interaction</param>
            public void SetBoundingBoxInteracted(int stableId, bool interacted)
            {
                m_boxInteractionStates[stableId] = interacted;
    
                // Mettre à jour la couleur de la bounding box
                if (m_stableIdToGameObject.ContainsKey(stableId) && m_stableIdToGameObject[stableId] != null)
                {
                    var img = m_stableIdToGameObject[stableId].GetComponent<Image>();
                    if (img != null)
                    {
                        img.color = interacted ? m_interactedBoxColor : m_boxColor;
                    }
                }
    
                // Déclencher l'événement d'interaction
                if (interacted)
                {
                    // Trouver la bounding box correspondante
                    var box = BoxDrawn.Find(b => b.StableId == stableId);
                    if (!box.Equals(default(BoundingBox)))
                    {
                        box.IsInteracted = true;
                        // Mettre à jour dans la liste
                        for (int i = 0; i < BoxDrawn.Count; i++)
                        {
                            if (BoxDrawn[i].StableId == stableId)
                            {
                                BoxDrawn[i] = box;
                                break;
                            }
                        }
                        OnBoundingBoxInteracted?.Invoke(box, stableId);
                    }
                }
            }
    
            /// <summary>
            /// Remet à zéro tous les états d'interaction
            /// </summary>
            public void ResetAllInteractions()
            {
                m_boxInteractionStates.Clear();
    
                // Remettre toutes les bounding boxes à leur couleur originale
                foreach (var gameObject in m_stableIdToGameObject.Values)
                {
                    if (gameObject != null)
                    {
                        var img = gameObject.GetComponent<Image>();
                        if (img != null)
                        {
                            img.color = m_boxColor;
                        }
                    }
                }
            }
    
            /// <summary>
            /// Obtient le nombre total de bounding boxes interagies
            /// </summary>
            /// <returns>Nombre de bounding boxes interagies</returns>
            public int GetInteractedBoxCount()
            {
                int count = 0;
                foreach (var state in m_boxInteractionStates.Values)
                {
                    if (state) count++;
                }
                return count;
            }
            #endregion
    
            #region BoundingBoxes functions
            public void SetLabels(TextAsset labelsAsset)
            {
                //Parse neural net m_labels
                m_labels = labelsAsset.text.Split('\n');
            }
    
            public void SetDetectionCapture(Texture image)
            {
                m_displayImage.texture = image;
                m_detectionCanvas.CapturePosition();
            }
    
            public void DrawUIBoxes(Tensor<float> output, Tensor<int> labelIDs, float imageWidth, float imageHeight)
            {
                // Update canvas position
                m_detectionCanvas.UpdatePosition();
    
                // Clear current boxes
                ClearAnnotations();
    
                var displayWidth = m_displayImage.rectTransform.rect.width;
                var displayHeight = m_displayImage.rectTransform.rect.height;
    
                var scaleX = displayWidth / imageWidth;
                var scaleY = displayHeight / imageHeight;
    
                var halfWidth = displayWidth / 2;
                var halfHeight = displayHeight / 2;
    
                var boxesFound = output.shape[0];
                if (boxesFound <= 0)
                {
                    OnObjectsDetected?.Invoke(0);
                    return;
                }
                var maxBoxes = Mathf.Min(boxesFound, 200);
    
                OnObjectsDetected?.Invoke(maxBoxes);
    
                //Get the camera intrinsics
                var intrinsics = PassthroughCameraUtils.GetCameraIntrinsics(CameraEye);
                var camRes = intrinsics.Resolution;
    
                //Draw the bounding boxes
                for (var n = 0; n < maxBoxes; n++)
                {
                    // Get bounding box center coordinates
                    var centerX = output[n, 0] * scaleX - halfWidth;
                    var centerY = output[n, 1] * scaleY - halfHeight;
                    var perX = (centerX + halfWidth) / displayWidth;
                    var perY = (centerY + halfHeight) / displayHeight;
    
                    // Get object class name
                    var classname = m_labels[labelIDs[n]].Replace(" ", "_");
    
                    // Obtenir l'ID stable pour cette classe
                    var stableId = GetStableIdForClass(classname);
    
                    // Get the 3D marker world position using Depth Raycast
                    var centerPixel = new Vector2Int(Mathf.RoundToInt(perX * camRes.x), Mathf.RoundToInt((1.0f - perY) * camRes.y));
                    var ray = PassthroughCameraUtils.ScreenPointToRayInWorld(CameraEye, centerPixel);
                    var worldPos = m_environmentRaycast.PlaceGameObjectByScreenPos(ray);
    
                    // Create a new bounding box
                    var box = new BoundingBox
                    {
                        CenterX = centerX,
                        CenterY = centerY,
                        ClassName = classname,
                        Width = output[n, 2] * scaleX,
                        Height = output[n, 3] * scaleY,
                        Label = $"Class: {classname}",
                        WorldPos = worldPos,
                        StableId = stableId,
                        IsInteracted = IsBoundingBoxInteracted(stableId)
                    };
    
                    // Add to the list of boxes
                    BoxDrawn.Add(box);
    
                    // Draw 2D box with direct interaction using stable ID
                    DrawClickableBox(box, stableId);
                }
            }
    
            private void ClearAnnotations()
            {
                foreach (var gameObject in m_stableIdToGameObject.Values)
                {
                    gameObject?.SetActive(false);
                }
                BoxDrawn.Clear();
            }
    
            private void DrawClickableBox(BoundingBox box, int stableId)
            {
                GameObject panel;
    
                // Check if the GameObject for this stable ID already exists
                if (m_stableIdToGameObject.ContainsKey(stableId) && m_stableIdToGameObject[stableId] != null)
                {
                    panel = m_stableIdToGameObject[stableId];
                    panel.SetActive(true);
                }
                else
                {
                    // Check for an available GameObject in the pool
                    panel = GetAvailableGameObjectFromPool();
                    if (panel == null)
                    {
                        panel = CreateNewClickableBox(m_boxColor, stableId);
                    }
                    else
                    {
                        // Reassign the panel to the stable ID
                        var button = panel.GetComponent<Button>();
                        if (button != null)
                        {
                            button.onClick.RemoveAllListeners();
                            button.onClick.AddListener(() => OnBoundingBoxClicked(stableId));
                        }
                    }
    
                    m_stableIdToGameObject[stableId] = panel;
                    panel.SetActive(true);
                }
    
                var img = panel.GetComponent<Image>();
                if (img != null)
                {
                    img.color = IsBoundingBoxInteracted(stableId) ? m_interactedBoxColor : m_boxColor;
                }
    
                //Set box position
                panel.transform.localPosition = new Vector3(box.CenterX, -box.CenterY, box.WorldPos.HasValue ? box.WorldPos.Value.z : 0.0f);
                //Set box rotation
                panel.transform.rotation = Quaternion.LookRotation(panel.transform.position - m_detectionCanvas.GetCapturedCameraPosition());
                //Set box size
                var rt = panel.GetComponent<RectTransform>();
                rt.sizeDelta = new Vector2(box.Width, box.Height);
                //Set label text
                var label = panel.transform.Find("ObjectLabel").GetComponent<Text>();
                label.text = box.Label;
                label.fontSize = 30;
    
                UpdateBoxCollider(panel, box.Width, box.Height);
            }
    
            private GameObject GetAvailableGameObjectFromPool()
            {
                foreach (var poolObject in m_boxPool)
                {
                    if (poolObject != null && !poolObject.activeInHierarchy)
                    {
                        bool isUsed = false;
                        foreach (var usedObject in m_stableIdToGameObject.Values)
                        {
                            if (usedObject == poolObject)
                            {
                                isUsed = true;
                                break;
                            }
                        }
                        if (!isUsed)
                        {
                            return poolObject;
                        }
                    }
                }
                return null;
            }
    
            private GameObject CreateNewClickableBox(Color color, int stableId)
            {
                //Create the box and set image
                var panel = new GameObject("ObjectBox_" + stableId);
                _ = panel.AddComponent<CanvasRenderer>();
                var img = panel.AddComponent<Image>();
                img.color = color;
                img.sprite = m_boxTexture;
                img.type = Image.Type.Sliced;
                img.fillCenter = false;
                panel.transform.SetParent(m_displayLocation, false);
    
                //Create the label
                var text = new GameObject("ObjectLabel");
                _ = text.AddComponent<CanvasRenderer>();
                text.transform.SetParent(panel.transform, false);
                var txt = text.AddComponent<Text>();
                txt.font = m_font;
                txt.color = m_fontColor;
                txt.fontSize = m_fontSize;
                txt.horizontalOverflow = HorizontalWrapMode.Overflow;
    
                var rt2 = text.GetComponent<RectTransform>();
                rt2.offsetMin = new Vector2(20, rt2.offsetMin.y);
                rt2.offsetMax = new Vector2(0, rt2.offsetMax.y);
                rt2.offsetMin = new Vector2(rt2.offsetMin.x, 0);
                rt2.offsetMax = new Vector2(rt2.offsetMax.x, 30);
                rt2.anchorMin = new Vector2(0, 0);
                rt2.anchorMax = new Vector2(1, 1);
    
                CreateBoxInteraction(panel, stableId);
    
                m_boxPool.Add(panel);
                return panel;
            }
    
            private void CreateBoxInteraction(GameObject panel, int stableId)
            {
                // Create the interaction surface GameObject
                var interactionSurface = new GameObject("BoxInteractionSurface");
                interactionSurface.transform.SetParent(panel.transform, false);
    
                // Configurate the RectTransform for the interaction surface
                var surfaceRect = interactionSurface.AddComponent<RectTransform>();
                surfaceRect.anchorMin = Vector2.zero;
                surfaceRect.anchorMax = Vector2.one;
                surfaceRect.offsetMin = Vector2.zero;
                surfaceRect.offsetMax = Vector2.zero;
    
                // Add the PlaneSurface component for interaction
                var planeSurface = interactionSurface.AddComponent<PlaneSurface>();
                planeSurface.Facing = PlaneSurface.NormalFacing.Forward;
    
                var clippedSurface = interactionSurface.AddComponent<ClippedPlaneSurface>();
                clippedSurface.InjectPlaneSurface(planeSurface);
    
                // Add the BoundsClipper component to manage the size of the interaction surface
                var boundsClipper = interactionSurface.AddComponent<BoundsClipper>();
                boundsClipper.Size = Vector3.one;
    
                var boxCollider = interactionSurface.AddComponent<BoxCollider>();
                boxCollider.isTrigger = true;
                boxCollider.size = new Vector3(1f, 1f, m_interactionDepth);
    
                // Added Button component for interaction
                var button = panel.AddComponent<Button>();
                button.targetGraphic = panel.GetComponent<Image>();
    
                var colors = button.colors;
                colors.normalColor = m_boxColor;
                colors.highlightedColor = m_boxHoverColor;
                colors.pressedColor = m_boxPressedColor;
                colors.selectedColor = m_boxHoverColor;
                colors.colorMultiplier = 1f;
                colors.fadeDuration = 0.1f;
                button.colors = colors;
    
                button.onClick.AddListener(() => OnBoundingBoxClicked(stableId));
    
                interactionSurface.name = "BoxInteractionSurface";
            }
    
            private void UpdateBoxCollider(GameObject panel, float width, float height)
            {
                var interactionSurface = panel.transform.Find("BoxInteractionSurface");
                if (interactionSurface != null)
                {
                    var boundsClipper = interactionSurface.GetComponent<BoundsClipper>();
                    var boxCollider = interactionSurface.GetComponent<BoxCollider>();
    
                    if (boundsClipper != null)
                    {
                        // Convert width and height to world units
                        float worldWidth = width / 1000f;
                        float worldHeight = height / 1000f;
    
                        boundsClipper.Size = new Vector3(worldWidth, worldHeight, m_interactionDepth);
                    }
    
                    if (boxCollider != null)
                    {
                        // Update the BoxCollider size based on the width and height
                        float colliderWidth = width / 1000f;
                        float colliderHeight = height / 1000f;
                        boxCollider.size = new Vector3(colliderWidth, colliderHeight, m_interactionDepth);
                    }
                }
            }
    
            private void OnBoundingBoxClicked(int stableId)
            {
                bool currentState = IsBoundingBoxInteracted(stableId);
                SetBoundingBoxInteracted(stableId, !currentState);
                var box = BoxDrawn.Find(b => b.StableId == stableId);
                if (!box.Equals(default(BoundingBox)))
                {
                    var className = box.ClassName;
                    var coordinates = new Vector3(box.CenterX, box.CenterY, box.WorldPos.HasValue ? box.WorldPos.Value.z : 0.0f);
                    detectedObjectToSceneManager.ObjectInstantiation(className, IsBoundingBoxInteracted(stableId), (Vector2)coordinates);
                }
            }
            #endregion
        }
    }
    ```
    
- **Librairies**
    - The [`Oculus.Interaction.Surfaces`](https://developer.oculus.com/documentation/unity/unity-isdk-interaction-surfaces/) provides **VR interaction components** like PlaneSurface and BoundsClipper for creating interactive 3D UI elements that respond to hand tracking and controller input.
    - The [`UnityEngine.UI`](https://docs.unity3d.com/Packages/com.unity.ugui@latest/) supplies **UI rendering system** including Image, Button, and Canvas components for creating interactive bounding box overlays with visual feedback and click detection.

**Detailed Functionality:**

Example: When inference results are received via `DrawUIBoxes()`, the system converts Sentis tensor data into BoundingBox structs with screen coordinates, performs raycasting to determine 3D world positions, then creates interactive UI panels with stable IDs based on object classes. Users can click bounding boxes to toggle interaction states, which updates visual colors and triggers object instantiation in the scene through the ObjectInstantiationManager.

- **SentisInferenceUiManager**: Main component that **orchestrates bounding box visualization and interaction**.
- **DrawUIBoxes()**: Core rendering function that **converts AI inference tensors to interactive UI elements**.
- **Stable ID Management**: Persistent identification system that **assigns consistent IDs to object classes**.
- **Object Pool Management**: Performance optimization system that **reuses GameObject instances** for bounding box rendering.
- **3D World Position Mapping**: Coordinate transformation pipeline that **converts 2D detection results to 3D world space** using passthrough camera intrinsics and environmental raycasting for accurate spatial object placement.

---

### Objects & Training

### Introduction

Currently, when an object is detected by the VR headset, users can interact with the bounding box to instantiate corresponding 3D models. At this stage, the system makes either read information about the object possible or grab the model to initiate the training phase. An intuitive system has been developed to easily add new objects for training purposes. In the XR scene, a GameObject named **ObjectManager** contains both a script and an object list that includes all 3D assets required for object detection.

![image.png](image%2010.png)

To add a new object, simply implement the same VR components:

- **Visual**: Model appearance and rendering
- **Interaction**: Asset collision detection with controllers. Update **rigidbody** and **target transform** within grab components.
- **Surface**: Bounding box interaction capabilities
- **Description**: Information display and data visualization

Make sure the game object is named like the targeted scene name. To understand why, refer to ObjectInstantiationManager part.

---

### ObjectInstantiationManager

The `ObjectInstantiationManager` class is designed to **manage 3D object instantiation and positioning** after interacting with the bounding boxes.

- **Code**
    
    ```csharp
    
    using System;
    using System.Collections;
    using UnityEngine;
    
    public class ObjectInstantiationManager : MonoBehaviour
    {
        [Header("List of every 3D models available for training")]
        [SerializeField] private GameObject objectList;
        [Header("Default spawn position when the pose estimation is not running")]
        [SerializeField] private GameObject spawnPosition;
        
        private void Start()
        {
            AddObjectToSceneComponent();
        }
        
        void Update()
        {
        }
        
        private void AddObjectToSceneComponent()
        {
            if(objectList == null)
            {
                Debug.LogError("Object List is not assigned in DetectedObjectToSceneManager.");
                return;
            }
            else
            {
                foreach (Transform child in objectList.transform)
                {
                    child.gameObject.AddComponent<OnTriggerObjectDetected>();
                }
            }
        }
        
        public void ObjectInstantiation(string className, bool boxState, Vector3 spawnPos)
        {
            foreach (Transform child in objectList.transform)
            {
                // Check if the child name matches the className, ignoring case and leading/trailing spaces
                if (string.Equals(className.Trim(), child.name, StringComparison.OrdinalIgnoreCase) ||
                    string.Equals(className, child.name, StringComparison.OrdinalIgnoreCase))
                {
                    if (boxState)
                    {
                        child.gameObject.SetActive(true);
                        StartCoroutine(UpdateObjectPosition(child.gameObject,spawnPos));
                    }
                    else
                    {
                        child.gameObject.SetActive(false);
                    }
                }
            }
        }
        
        private IEnumerator UpdateObjectPosition(GameObject Object,Vector3 spawnPos)
        {
            if (Object.gameObject.activeSelf)
            {
                while (true)
                {
                    // Update the position of the object to the spawn position
                    spawnPos.z = spawnPos.z == 0f ? spawnPosition.transform.position.z : spawnPos.z;
                    Object.transform.position = spawnPosition.transform.position;
                    // Wait 5 miliseconds before the next update
                    yield return new WaitForSeconds(5f);
                    if(!Object.gameObject.activeSelf)
                    {
                        // If the object is not active, stop the coroutine
                        yield break;
                    }
                }
            }
        }
    }
    ```
    

**Detailed Functionality:**

Example: When a user clicks a "bottle" bounding box in the detection interface, `ObjectInstantiation("bottle", true, worldPosition)` searches the objectList for a matching 3D bottle model, activates it, and starts continuous position updates every 5 seconds. If the bounding box is deselected, the 3D model becomes invisible while preserving its state for potential reactivation during the training session.

- **ObjectInstantiationManager**: Main orchestration component that **bridges AI detection results with object instantiation.**
- **ObjectInstantiation()**: Core activation function that **matches detected class names to 3D models** using case-insensitive comparison and toggles object visibility based on bounding box interaction states.
- **UpdateObjectPosition()**: Continuous synchronization coroutine that **maintains spatial alignment between detection coordinates and 3D model placement.**
- **AddObjectToSceneComponent()**: Add OnTriggerObjectDetected component that allow any object within the object list to load a scene based on their naiming.

```csharp
using UnityEngine;
using UnityEngine.SceneManagement;

public class OnTriggerObjectDetected : MonoBehaviour
{
    private void OnTriggerEnter(Collider other)
    {
        SceneManager.LoadScene(this.gameObject.name);
    }
}
```

---

### Training scenes

To add a new training scene, simply create a scene into the `Assets/CTX/ObjectDetection/Scenes/Training` folder. Then, add the scene to the build profiles so it is saved when the building the apk.

![image.png](image%2011.png)

---

## Pose estimation

### Introduction

**MegaPose** is a 6D pose estimation approach  that is trained on millions of synthetic scenes with thousands of different objects and can be applied *without re-training* to estimate the pose of any novel object, given a CAD model and a region of interest displaying the object. It can be used to rapidly deploy visually guided robotic manipulation systems in novel scenes containing novel objects.

---

### Unity

### Overview

Implementing the pose estimation system requires bidirectional data communication between the VR headset and computer across all stages—acquisition, processing, and rendering. Two script are available for communicating with the computer when using the headset.

---

### TCP Communication

**Overview**

- The `TCPFrameSender.cs` script is designed to **manage TCP communication with external MegaPose servers** for Meta XR applications.
    - **Code**
        
        ```csharp
        using System;
        using System.Collections;
        using System.Collections.Generic;
        using System.Net.Sockets;
        using System.Threading.Tasks;
        using UnityEngine;
        using System.Text;
        using Unity.Sentis;
        using PassthroughCameraSamples.MegaPose;
        
        namespace PassthroughCameraSamples.MultiObjectDetection
        {
        ///<summary>/// Camera data for MegaPose processing///</summary>
            [System.Serializable]
            public class CameraData
            {
                public Vector3 position;
                public Vector3 rotation;
                public Vector3 forward;
                public Vector3 right;
                public Vector3 up;
                public float fieldOfView;
                public float nearClipPlane;
                public float farClipPlane;
                public Vector3 passthroughPosition;
                public Quaternion passthroughRotation;
                public float[] intrinsicMatrix;
                public float aspectRatio;
                public int imageWidth;
                public int imageHeight;
            }
        
        ///<summary>/// 2D bounding box detection data///</summary>
            [System.Serializable]
            public class BoundingBox
            {
                public float x1, y1, x2, y2;
                public float confidence;
                public int classId;
                public string className;
            }
        
        ///<summary>/// Frame data sent to MegaPose server///</summary>
            [System.Serializable]
            public class FrameData
            {
                public CameraData cameraData;
                public List<BoundingBox> boundingBoxes;
                public long timestamp;
            }
        
        ///<summary>/// Simplified TCP communication for MegaPose server///</summary>
            public class TCPFrameSender : MonoBehaviour
            {
                [Header("TCP Configuration")]
                [SerializeField] private string serverIP = "192.168.50.10";
                [SerializeField] private int serverPort = 8888;
                [SerializeField] private bool autoConnect = true;
        
                [Header("Frame Settings")]
                [SerializeField] private int maxImageWidth = 640;
                [SerializeField] private int maxImageHeight = 640;
                [SerializeField] private int jpegQuality = 75;
        
                [Header("Input")]
                [SerializeField] private OVRInput.RawButton sendButton = OVRInput.RawButton.B;
        
                [Header("VR Camera")]
                [SerializeField] public PassthroughCameraEye Eye = PassthroughCameraEye.Right;
        
        // Core components
                private TcpClient tcpClient;
                private NetworkStream stream;
                private Camera vrCamera;
                private MegaPoseReceiver megaPoseReceiver;
        
        // State
                public bool isConnected = false;
                private bool isSending = false;
        
        // Current frame data
                private readonly List<BoundingBox> currentBoundingBoxes = new List<BoundingBox>();
                private string[] labels;
                private Texture lastFrameTexture;
        
                #region Unity Lifecycle
                void Start()
                {
                    megaPoseReceiver = GetComponent<MegaPoseReceiver>();
                    if (autoConnect) ConnectToServer();
                }
        
                void Update()
                {
                    if (OVRInput.GetUp(sendButton) && isConnected && !isSending)
                    {
                        SendCurrentFrame();
                    }
                }
        
                void OnDestroy() => Disconnect();
                #endregion
        
                #region Public API
        ///<summary>/// Connect to MegaPose TCP server///</summary>
                public async void ConnectToServer()
                {
                    if (isConnected) return;
        
                    try
                    {
                        tcpClient = new TcpClient();
                        await tcpClient.ConnectAsync(serverIP, serverPort);
                        stream = tcpClient.GetStream();
                        isConnected = true;
                        Debug.Log($"Connected to MegaPose server at {serverIP}:{serverPort}");
                        StartCoroutine(ReceiveResponsesCoroutine());
                    }
                    catch (Exception e)
                    {
                        Debug.LogError($"Connection failed: {e.Message}");
                        isConnected = false;
                    }
                }
        
        ///<summary>/// Disconnect from server///</summary>
                public void Disconnect()
                {
                    isConnected = false;
                    stream?.Close();
                    tcpClient?.Close();
                    Debug.Log("Disconnected from server");
                }
        
        ///<summary>/// Set VR camera reference///</summary>
                public void SetVRCamera(Camera camera) => vrCamera = camera;
        
        ///<summary>/// Set detection labels///</summary>
                public void SetLabels(string[] labelArray) => labels = labelArray;
        
        ///<summary>/// Update detection results///</summary>
                public void UpdateBoundingBoxes(Tensor<float> output, Tensor<int> labelIDs, int inputWidth, int inputHeight)
                {
                    currentBoundingBoxes.Clear();
                    if (output == null || labelIDs == null) return;
        
                    int numDetections = output.shape[0];
                    for (int i = 0; i < numDetections; i++)
                    {
                        currentBoundingBoxes.Add(new BoundingBox
                        {
                            x1 = output[i, 0] / inputWidth,
                            y1 = output[i, 1] / inputHeight,
                            x2 = output[i, 2] / inputWidth,
                            y2 = output[i, 3] / inputHeight,
                            confidence = output[i, 4],
                            classId = labelIDs[i],
                            className = GetClassName(labelIDs[i])
                        });
                    }
                }
        
        ///<summary>/// Update current frame texture///</summary>
                public void UpdateCurrentFrame(Texture texture) => lastFrameTexture = texture;
                #endregion
        
                #region Frame Transmission
        ///<summary>/// Send current frame to MegaPose server///</summary>
                public void SendCurrentFrame()
                {
                    if (!isConnected || isSending || lastFrameTexture == null) return;
                    StartCoroutine(SendFrameCoroutine());
                }
        
                private IEnumerator SendFrameCoroutine()
                {
                    isSending = true;
        
                    try
                    {
        // Convert texture to JPEG
                        byte[] imageData = TextureToJPEG(lastFrameTexture);
                        if (imageData == null) yield break;
        
        // Prepare frame data
                        var frameData = new FrameData
                        {
                            cameraData = GetCameraData(),
                            boundingBoxes = new List<BoundingBox>(currentBoundingBoxes),
                            timestamp = DateTimeOffset.UtcNow.ToUnixTimeMilliseconds()
                        };
        
        // Send data
                        yield return StartCoroutine(SendDataCoroutine(frameData, imageData));
                    }
                    finally
                    {
                        isSending = false;
                    }
                }
        
                private IEnumerator SendDataCoroutine(FrameData frameData, byte[] imageData)
                {
                    var sendTask = Task.Run(async () =>
                    {
                        try
                        {
        // Send JSON metadata
                            string jsonData = JsonUtility.ToJson(frameData);
                            byte[] jsonBytes = Encoding.UTF8.GetBytes(jsonData);
                            byte[] jsonSizeBytes = BitConverter.GetBytes(jsonBytes.Length);
        
                            await stream.WriteAsync(jsonSizeBytes, 0, 4);
                            await stream.WriteAsync(jsonBytes, 0, jsonBytes.Length);
        
        // Send image data
                            byte[] imageSizeBytes = BitConverter.GetBytes(imageData.Length);
                            await stream.WriteAsync(imageSizeBytes, 0, 4);
                            await stream.WriteAsync(imageData, 0, imageData.Length);
        
                            await stream.FlushAsync();
                            Debug.Log($"Frame sent: {currentBoundingBoxes.Count} objects detected");
                        }
                        catch (Exception e)
                        {
                            Debug.LogError($"Send error: {e.Message}");
                            isConnected = false;
                        }
                    });
        
                    while (!sendTask.IsCompleted) yield return null;
                }
                #endregion
        
                #region Data Reception
                private IEnumerator ReceiveResponsesCoroutine()
                {
                    while (isConnected)
                    {
                        yield return StartCoroutine(TryReceiveResponse());
                        yield return new WaitForSeconds(0.033f);
                    }
                }
        
                private IEnumerator TryReceiveResponse()
                {
                    var receiveTask = Task.Run(async () =>
                    {
                        try
                        {
                            if (stream?.DataAvailable == true)
                            {
        // Read response size
                                byte[] sizeBuffer = new byte[4];
                                int bytesRead = await stream.ReadAsync(sizeBuffer, 0, 4);
                                if (bytesRead != 4) return null;
        
                                int responseSize = BitConverter.ToInt32(sizeBuffer, 0);
                                if (responseSize <= 0 || responseSize > 1024 * 1024) return null;
        
        // Read response data
                                byte[] responseBuffer = new byte[responseSize];
                                int totalRead = 0;
                                while (totalRead < responseSize)
                                {
                                    int chunkSize = await stream.ReadAsync(responseBuffer, totalRead, responseSize - totalRead);
                                    if (chunkSize == 0) break;
                                    totalRead += chunkSize;
                                }
        
                                return totalRead == responseSize ? Encoding.UTF8.GetString(responseBuffer) : null;
                            }
                        }
                        catch (Exception e)
                        {
                            Debug.LogError($"Receive error: {e.Message}");
                            isConnected = false;
                        }
                        return null;
                    });
        
                    while (!receiveTask.IsCompleted) yield return null;
        
                    string response = receiveTask.Result;
                    if (!string.IsNullOrEmpty(response) && response.Contains("poses_6dof"))
                    {
                        megaPoseReceiver?.ProcessMegaPoseResponse(response);
                    }
                }
                #endregion
        
                #region Helper Methods
                private CameraData GetCameraData()
                {
                    if (vrCamera == null) return new CameraData();
        
                    var transform = vrCamera.transform;
                    var cameraPose = PassthroughCameraUtils.GetCameraPoseInWorld(Eye);
                    var intrinsic = CalculateIntrinsicMatrix();
        
                    return new CameraData
                    {
                        position = transform.position,
                        rotation = transform.eulerAngles,
                        forward = transform.forward,
                        right = transform.right,
                        up = transform.up,
                        fieldOfView = vrCamera.fieldOfView,
                        nearClipPlane = vrCamera.nearClipPlane,
                        farClipPlane = vrCamera.farClipPlane,
                        passthroughPosition = cameraPose.position,
                        passthroughRotation = cameraPose.rotation,
                        intrinsicMatrix = intrinsic,
                        aspectRatio = vrCamera.aspect,
                        imageWidth = maxImageWidth,
                        imageHeight = maxImageHeight
                    };
                }
        
                private float[] CalculateIntrinsicMatrix()
                {
                    if (vrCamera == null) return new float[9];
        
                    float fovRadians = vrCamera.fieldOfView * Mathf.Deg2Rad;
                    float fy = maxImageHeight / (2f * Mathf.Tan(fovRadians / 2f));
                    float fx = fy * vrCamera.aspect;
                    float cx = maxImageWidth / 2f;
                    float cy = maxImageHeight / 2f;
        
                    return new float[] { fx, 0, cx, 0, fy, cy, 0, 0, 1 };
                }
        
                private byte[] TextureToJPEG(Texture texture)
                {
                    if (texture == null) return null;
        
                    try
                    {
                        var renderTexture = RenderTexture.GetTemporary(
                            Mathf.Min(texture.width, maxImageWidth),
                            Mathf.Min(texture.height, maxImageHeight),
                            0, RenderTextureFormat.ARGB32);
        
                        Graphics.Blit(texture, renderTexture);
                        RenderTexture.active = renderTexture;
        
                        var texture2D = new Texture2D(renderTexture.width, renderTexture.height, TextureFormat.RGB24, false);
                        texture2D.ReadPixels(new Rect(0, 0, renderTexture.width, renderTexture.height), 0, 0);
                        texture2D.Apply();
        
                        byte[] jpegData = texture2D.EncodeToJPG(jpegQuality);
        
                        RenderTexture.active = null;
                        RenderTexture.ReleaseTemporary(renderTexture);
                        DestroyImmediate(texture2D);
        
                        return jpegData;
                    }
                    catch (Exception e)
                    {
                        Debug.LogError($"Texture conversion error: {e.Message}");
                        return null;
                    }
                }
        
                private string GetClassName(int classId)
                {
                    return (labels != null && classId >= 0 && classId < labels.Length) ? labels[classId] : classId.ToString();
                }
                #endregion
            }
        }
        
        ```
        
    - **Libraries**
        - The [`System.Net.Sockets`](https://docs.microsoft.com/en-us/dotnet/api/system.net.sockets) namespace provides **TCP network communication** through TcpClient and NetworkStream for reliable bidirectional data exchange with external MegaPose pose estimation servers.
        - The [`System.Threading.Tasks`](https://docs.microsoft.com/en-us/dotnet/api/system.threading.tasks) library delivers **asynchronous operation support** enabling non-blocking network communication and concurrent data transmission without impacting VR frame rates.
        - The [`System.Text`](https://docs.microsoft.com/en-us/dotnet/api/system.text) framework provides **encoding utilities** for JSON serialization and UTF-8 string conversion ensuring reliable data format consistency across network protocols.

**Detailed Functionality:**

Example: When the B controller button is pressed during object detection, `SendCurrentFrame()` captures the current passthrough camera texture, converts it to JPEG format, packages detection results with comprehensive camera intrinsic data, then transmits everything via TCP to a MegaPose server at 192.168.50.10:8888. The system continuously listens for 6DOF pose responses and forwards them to the MegaPoseReceiver for real-time visualization.

- **TCPFrameSender**: Main communication orchestrator that **manages bidirectional TCP data exchange** between Unity VR environments and external MegaPose pose estimation systems.
- **SendCurrentFrame()**: Core transmission function that **packages camera frames with detection metadata** including JPEG-compressed images, bounding box coordinates, camera intrinsic, and passthrough pose data for external AI processing.
- **Asynchronous Network Operations**: Non-blocking communication framework that **maintains VR performance** while handling TCP transmission and reception through Task-based coroutines preventing frame rate degradation.
- **Texture Conversion Pipeline**: Optimized image processing workflow that **converts Unity textures to JPEG format** with configurable quality settings and resolution constraints for efficient network transmission.

---

### Megapose

**Overview**

- The `MegaPoseReceiver.cs` script is designed to **manage 6DOF pose data reception and real-time visualization** for XR applications, specifically handling JSON deserialization of MegaPose responses and creating dynamic 3D object representations with spatial positioning in Unity.
    - **Code**
        
        ```csharp
        using System;
        using System.Collections.Generic;
        using PassthroughCameraSamples.MultiObjectDetection;
        using UnityEngine;
        
        namespace PassthroughCameraSamples.MegaPose
        {
        ///<summary>/// Serializable data structure for 3D position data///</summary>
            [System.Serializable]
            public class Vector3Data
            {
                public float x, y, z;
        
                public Vector3 ToUnityVector3() => new Vector3(x, y, z);
            }
        
        ///<summary>/// Serializable data structure for quaternion rotation data///</summary>
            [System.Serializable]
            public class QuaternionData
            {
                public float x, y, z, w;
        
                public Quaternion ToUnityQuaternion() => new Quaternion(x, y, z, w);
            }
        
        ///<summary>/// Represents a 6DOF pose with position, rotation, and confidence///</summary>
            [System.Serializable]
            public class Pose6DOF
            {
                public string label;
                public Vector3Data position;
                public QuaternionData rotation;
                public float confidence;
            }
        
        ///<summary>/// Response structure for MegaPose TCP data///</summary>
            [System.Serializable]
            public class MegaPoseResponse
            {
                public List<Pose6DOF> poses_6dof;
            }
        
        ///<summary>/// Handles MegaPose data reception and visualization of 6DOF poses///</summary>
            public class MegaPoseReceiver : MonoBehaviour
            {
                [Header("Object Visualization")]
                [SerializeField] private GameObject defaultObjectPrefab;
                [SerializeField] private bool visualizePoses = true;
                [SerializeField] private float objectScale = 1.0f;
        
                [Header("Burst Settings")]
                [SerializeField] private OVRInput.RawButton clearButton = OVRInput.RawButton.X;
        
        // Private fields
                private TCPFrameSender tcpSender;
                private readonly Dictionary<string, GameObject> objectPrefabs = new Dictionary<string, GameObject>();
                private readonly Dictionary<string, GameObject> currentVisualizedObjects = new Dictionary<string, GameObject>();
                private readonly Dictionary<string, Pose6DOF> latestPoses = new Dictionary<string, Pose6DOF>();
        
        // Events
                public System.Action<List<Pose6DOF>> OnPosesReceived;
        
                #region Unity Lifecycle
                void Start()
                {
                    InitializeTCPConnection();
                }
        
                void Update()
                {
                    HandleInput();
                }
                #endregion
        
                #region Initialization
                private void InitializeTCPConnection()
                {
                    tcpSender = GetComponent<TCPFrameSender>() ?? FindAnyObjectByType<TCPFrameSender>();
                }
                #endregion
        
                #region Input Handling
                private void HandleInput()
                {
        // Clear objects with controller X button (by default)
                    if (OVRInput.GetUp(clearButton))
                    {
                        ClearAllVisualizedObjects();
                    }
                }
                #endregion
        
                #region Data Processing
        ///<summary>/// Processes incoming MegaPose JSON response and updates visualizations///</summary>///<paramname="jsonResponse">JSON string containing MegaPose data</param>
                public void ProcessMegaPoseResponse(string jsonResponse)
                {
                    if (string.IsNullOrEmpty(jsonResponse))
                    {
                        return;
                    }
        
                    try
                    {
                        var response = JsonUtility.FromJson<MegaPoseResponse>(jsonResponse);
        
                        if (response?.poses_6dof == null)
                        {
                            return;
                        }
        
                        if (visualizePoses)
                        {
                            VisualizePoses(response.poses_6dof);
                        }
        
                        OnPosesReceived?.Invoke(response.poses_6dof);
                    }
                    catch (Exception e)
                    {
                        Debug.LogError($"Error parsing MegaPose response: {e.Message}");
                    }
                }
                #endregion
        
                #region Pose Visualization
        ///<summary>/// Visualizes the received poses by creating or updating GameObjects///</summary>
                private void VisualizePoses(List<Pose6DOF> poses)
                {
                    var updatedObjects = new HashSet<string>();
        
                    foreach (var pose in poses)
                    {
                        if (pose?.position == null || pose.rotation == null) continue;
        
                        string objectId = GenerateObjectId(pose);
                        updatedObjects.Add(objectId);
        
                        var obj = GetOrCreatePoseObject(objectId, pose);
                        if (obj != null)
                        {
                            UpdateObjectPose(obj, pose);
                        }
                    }
                }
        
        ///<summary>/// Generates a unique object ID based on pose data///</summary>
                private string GenerateObjectId(Pose6DOF pose)
                {
                    return $"{pose.label}_{pose.position.x:F2}_{pose.position.y:F2}_{pose.position.z:F2}";
                }
        
        ///<summary>/// Gets existing object or creates a new one for the given pose///</summary>
                private GameObject GetOrCreatePoseObject(string objectId, Pose6DOF pose)
                {
        // Check if object already exists
                    if (currentVisualizedObjects.TryGetValue(objectId, out GameObject existingObj) && existingObj != null)
                    {
                        return existingObj;
                    }
        
        // Create new object
                    var newObj = CreatePoseObject(pose);
                    if (newObj != null)
                    {
                        currentVisualizedObjects[objectId] = newObj;
                    }
        
                    return newObj;
                }
        
        ///<summary>/// Creates a new GameObject to represent the given pose///</summary>
                private GameObject CreatePoseObject(Pose6DOF pose)
                {
                    var prefab = GetPrefabForLabel(pose.label);
                    if (prefab == null)
                    {
                        return null;
                    }
        
                    var obj = Instantiate(prefab);
                    obj.name = $"MegaPose_{pose.label}_{pose.confidence:F2}";
        
                    ConfigurePoseObject(obj, pose);
                    return obj;
                }
        
        ///<summary>/// Gets the appropriate prefab for the given label///</summary>
                private GameObject GetPrefabForLabel(string label)
                {
                    return objectPrefabs.TryGetValue(label, out GameObject specificPrefab) ? specificPrefab : defaultObjectPrefab;
                }
        
        ///<summary>/// Configures a pose object with proper scale and material///</summary>
                private void ConfigurePoseObject(GameObject obj, Pose6DOF pose)
                {
                    UpdateObjectPose(obj, pose);
                    obj.transform.localScale = Vector3.one * objectScale;
                }
        
        ///<summary>/// Updates the position and rotation of an object based on pose data///</summary>
                private void UpdateObjectPose(GameObject obj, Pose6DOF pose)
                {
                    if (obj == null || pose?.position == null || pose.rotation == null) return;
        
                    obj.transform.position = pose.position.ToUnityVector3();
                    obj.transform.rotation = pose.rotation.ToUnityQuaternion();
                }
                #endregion
        
                #region Public API
        
        ///<summary>/// Clears all currently visualized objects///</summary>
                public void ClearAllVisualizedObjects()
                {
                    foreach (var obj in currentVisualizedObjects.Values)
                    {
                        if (obj != null)
                        {
                            Destroy(obj);
                        }
                    }
        
                    currentVisualizedObjects.Clear();
                }
                #endregion
            }
        }
        
        ```
        
    - **Libraries**
        - The [`System.Collections.Generic`](https://docs.microsoft.com/en-us/dotnet/api/system.collections.generic) namespace provides **efficient data management** through Dictionary and HashSet collections for tracking visualized objects, pose data, and unique identifiers with optimized lookup performance.
        - The [`PassthroughCameraSamples.MultiObjectDetection`](https://developer.oculus.com/documentation/unity/) delivers **TCP integration capabilities** enabling seamless communication with the TCPFrameSender component for receiving pose estimation data from external MegaPose servers.
        - The [`System`](https://docs.microsoft.com/en-us/dotnet/api/system) core library supplies **JSON deserialization support.**

**Detailed Functionality:**

Example: When MegaPose server responds with JSON containing 6DOF poses for detected objects, `ProcessMegaPoseResponse()` deserializes the data, extracts position and rotation information, then creates or updates corresponding 3D GameObjects in the scene with precise spatial coordinates. The X controller button allows users to instantly clear all visualized poses for scene reset during pose estimation workflows.

- **MegaPoseReceiver**: Streamlined orchestration component that **manages essential 6DOF pose visualization.**
- **ProcessMegaPoseResponse()**: Core deserialization function that **converts JSON pose data into Unity GameObjects**.
- **Streamlined Visualization Pipeline**: Optimized rendering workflow that **creates and updates 3D object representations** based on incoming pose data.
- **Essential Object Management**: Core tracking system that **handles GameObject lifecycle** including creation, positioning, and cleanup operations with simplified ID generation based on object labels and spatial coordinates.

---

### Python

### Main

**Overview**

- The `main.py` script is designed to **orchestrate  pipeline** with the TCP server. It serves as a hub to implement new treatment using the data from the Unity server.
    - **Code**
        
        ```python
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
        
        ```
        
    - **Libraries**
        - The [`argparse`](https://docs.python.org/3/library/argparse.html) module provides **command-line interface management** enabling flexible configuration of server settings, MegaPose models, GUI options, and data storage parameters for streamlined deployment.
        - The [`pathlib`](https://docs.python.org/3/library/pathlib.html) library delivers **modern file system operations** including mesh file discovery, directory handling, and cross-platform path management for asset loading workflows.
        - The [`os`](https://docs.python.org/3/library/os.html) module supplies **environment configuration** for MegaPose data directories and system-level settings required for proper pose estimation initialization.
        - The [`megapose.config`](https://github.com/megapose6d/megapose6d) framework provides **MegaPose environment setup** including local data directory configuration and integration with the pose estimation pipeline. The local data directory must be downloaded and place within your tcp folder.

**Detailed Functionality:**

Example: 
Running `python main.py --gui --megapose-model megapose-1.0-RGB --mesh-dir ./meshes`initializes the streamlined system with GUI visualization, RGB pose estimation model, automatically loads all .ply/.obj meshes from the specified directory, then starts the server listening for Unity VR connections.

- **Main (Simplified)**: Streamlined orchestration script that **manages essential system initialization**, ****used to add new treatment in the future.
- **Essential Treatment Loading**: Simplified initialization system that **focuses on MegaPose integration** for the moment, with automatic mesh loading and basic error handling for pose estimation workflows.
- **Automatic Mesh Discovery**: Efficient asset loading that **scans directories for 3D meshes** using pattern matching for .ply and .obj files.

---

### Server

**Overview**

- The `Server.py` script is designed to **manage TCP server communication and basic data processing** for Unity VR applications, specifically handling frame reception from Unity clients.
    - **Code**
        
        ```python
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
        ```
        
    - **Libraries**
        - The [`socket`](https://docs.python.org/3/library/socket.html) library provides **TCP network communication** enabling reliable bidirectional data exchange between Python servers and Unity VR clients for real-time frame transmission and pose estimation workflows.
        - The [`threading`](https://docs.python.org/3/library/threading.html) module delivers **concurrent client handling** allowing multiple Unity connections and asynchronous data processing without blocking the main server thread during intensive computations.
        - The [`cv2` (OpenCV)](https://opencv.org/) framework supplies **computer vision utilities** for image decoding and bounding box visualization.
        - The [`numpy`](https://numpy.org/) library provides **efficient array operations** for matrix calculations, camera intrinsic processing, and coordinate transformations required for 6DOF pose estimation algorithms.

**Detailed Functionality:**

Example: When Unity sends frame data, the server receives JPEG images with metadata, automatically saves them to timestamped directories, displays frames with bounding boxes if GUI is enabled, then sends basic confirmation responses back to Unity. The system supports optional treatment integration for pose estimation.

- **Server** : Communication orchestrator that **manages TCP communications.**
- **Basic Frame Processing**: Lightweight data handling system that **processes Unity frames for visualization and logging.**
- **Simplified Data Storage**: Efficient file management that **organizes received images and metadata** into timestamped session directories.
- **Streamlined Response System**: Simplified communication protocol that **sends confirmation and pose data** using JSON formatting to Uniyu.

---

### Megapose

**Overview**

- The `megapose_treatment.py` script is designed to **manage 6DOF pose estimation processing** for the Meta XR applications for detected objects in Unity VR environments. Download the local_data directory from Thierry Ravet to test Megapose on a Screwdriver from Metabo.
    - **Code**
        
        ```python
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
        
        ```
        
    - **Libraries**
        - The [`megapose`](https://github.com/megapose6d/megapose6d) framework provides **6DOF pose estimation capabilities** including RigidObject datasets, pose inference pipelines, and coordinate transformation utilities for accurate object tracking in 3D space.
        - The [`ultralytics`](https://ultralytics.com/) YOLO library delivers **real-time object detection** enabling automatic bounding box generation and classification for objects before pose estimation processing.
        - The [`scipy.spatial.transform`](https://scipy.org/) module supplies **rotation mathematics** including quaternion conversions, rotation matrix operations, and coordinate system transformations for accurate pose calculations.
        - The [`cv2` (OpenCV)](https://opencv.org/) framework provides **computer vision utilities** for image processing, visualization, GUI display, and coordinate transformations between different image formats.

**Detailed Functionality:**

Example: When processing a frame, the system decodes the image, extracts camera data using dedicated helper methods, runs YOLO detection through modular functions, executes MegaPose inference with proper error handling, then transforms results to Unity coordinates using optimized matrix operations.

- **MegaPoseTreatment**: Main processing orchestrator that **manages complete 6DOF pose estimation pipeline.**
- **YOLO Integration**: Hybrid detection pipeline that **combines YOLO object detection with MegaPose pose estimation**.
- **Coordinate System Transformation**: Complex mathematical processing that **converts between multiple coordinate systems**.
- **Dynamic Mesh Loading**: Asset management system that **supports runtime 3D object addition.**
- **VR Camera Integration**: Specialized calibration system that **processes Meta Quest camera intrinsics** including passthrough positioning, rotation quaternions, and field-of-view parameters for accurate spatial pose calculations in mixed reality environments.
</aside>

# Project tasks

[Tasks](Tasks%201ac7155bcee78061b7a4cefd1ad48e68.csv)