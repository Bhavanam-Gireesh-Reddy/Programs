import os
import shutil

def copy_and_rename_images(source_folder, destination_folder):
    """
    Copies images from a source folder to a destination folder,
    renaming them into a numerical sequence.

    Args:
        source_folder (str): The path to the folder containing the original images.
        destination_folder (str): The path to the folder where renamed images will be saved.
    """
    # Supported image file extensions
    image_extensions = ('.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff')
    
    # --- 1. Check Source and Create Destination ---
    if not os.path.isdir(source_folder):
        print(f"Error: Source folder not found at '{source_folder}'")
        return

    if not os.path.exists(destination_folder):
        try:
            os.makedirs(destination_folder)
            print(f"Created destination folder: '{destination_folder}'")
        except Exception as e:
            print(f"Error creating destination folder: {e}")
            return
            
    # --- 2. Find and Sort Images ---
    try:
        image_files = [f for f in os.listdir(source_folder) if f.lower().endswith(image_extensions)]
        image_files.sort() # Sort for consistent order
    except Exception as e:
        print(f"Error reading source directory: {e}")
        return

    if not image_files:
        print(f"No images found in '{source_folder}'.")
        return
        
    print(f"Found {len(image_files)} images to copy and rename.")
    
    # --- 3. Copy and Rename Loop ---
    counter = 1
    for filename in image_files:
        # Get the file extension
        file_ext = os.path.splitext(filename)[1]
        
        # Define old and new paths
        old_path = os.path.join(source_folder, filename)
        new_filename = f"{counter}{file_ext}"
        new_path = os.path.join(destination_folder, new_filename)
        
        # Copy the file to the new location with the new name
        try:
            shutil.copy2(old_path, new_path) # copy2 preserves metadata
            print(f"Copied '{filename}' to '{new_filename}'")
            counter += 1
        except Exception as e:
            print(f"Error copying '{filename}': {e}")
            
    print("\nProcess complete! ✅")


# --- HOW TO USE ---

# 1. Define the source folder where your original images are.
#    I've used the exact path you provided.
source_path = r"C:/Users/hp/Downloads/Sign Language Datasets/ASL/Z"

# 2. Define the new folder where you want to save the renamed images.
#    It's good practice to name it something clear.
destination_path = r"C:/Users/hp/Downloads/Sign Language Datasets/ASL/Z_renamed"

# 3. Run the function
copy_and_rename_images(source_path, destination_path)