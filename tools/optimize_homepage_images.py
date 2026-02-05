
import os
import shutil
from PIL import Image

# Configuration
BACKUP_DIR = "assets/images/backup"
TARGETS = {
    # path: max_width
    "assets/images/home/sub1.webp": 1080, # Reduced from 1920 to 1080 for better mobile/web performance
    "assets/images/story.webp": 800,
    "assets/images/works/STREET/DSC00407.webp": 600,
    "assets/images/works/WILD LIFE/_DSC0190_1.webp": 600,
    "assets/images/works/LANDSCAPE/_DSC0041.webp": 600,
    "assets/images/works/EXHIBITION/DSC00234 (3).webp": 600,
    "assets/images/exhibition.webp": 1080
}

def optimize_images():
    # Ensure backup directory exists
    if not os.path.exists(BACKUP_DIR):
        os.makedirs(BACKUP_DIR)
        print(f"Created backup directory: {BACKUP_DIR}\n")

    for file_path, max_width in TARGETS.items():
        if not os.path.exists(file_path):
            print(f"Skipping (not found): {file_path}")
            continue

        # Backup
        filename = os.path.basename(file_path)
        backup_path = os.path.join(BACKUP_DIR, filename)
        if not os.path.exists(backup_path):
            shutil.copy2(file_path, backup_path)
            print(f"Backed up: {filename}")

        # Process
        try:
            with Image.open(file_path) as img:
                original_size = os.path.getsize(file_path)
                width, height = img.size
                
                # Resize if needed
                if width > max_width:
                    new_height = int(height * (max_width / width))
                    img = img.resize((max_width, new_height), Image.Resampling.LANCZOS)
                    print(f"Resizing {filename}: {width}x{height} -> {max_width}x{new_height}")
                else:
                    print(f"Dimensions OK for {filename}: {width}x{height} (Max: {max_width})")

                # Save optimized
                img.save(file_path, "WEBP", quality=80, optimize=True)
                
                new_size = os.path.getsize(file_path)
                savings = original_size - new_size
                percent = (savings / original_size) * 100
                
                print(f"Optimized {filename}: {original_size/1024:.1f}KB -> {new_size/1024:.1f}KB ({percent:.1f}% savings)")
                print("-" * 40)
                
        except Exception as e:
            print(f"Error processing {file_path}: {e}")

if __name__ == "__main__":
    current_dir = os.getcwd()
    print(f"Running optimization in: {current_dir}")
    optimize_images()
    print("\nOptimization Complete.")
