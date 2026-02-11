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
        
        # Remove the background (rembg library)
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
        print("  Background Changer Processing")
        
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
        print("⚠️  'data' directory not found.")
        print("   Creating 'data' directory - please add your images there and run again.")
        os.makedirs('data', exist_ok=True)
        return None


if __name__ == "__main__":
    main()