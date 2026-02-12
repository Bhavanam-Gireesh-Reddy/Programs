import os
import shutil

def merge_folders_by_name(source_directory, destination_directory, prefix=""):
    """
    Copies files from subfolders in a source directory to subfolders with
    the same name in a destination directory.

    Args:
        source_directory (str): Path to the main folder containing source subfolders.
        destination_directory (str): Path to the main folder where files will be copied.
        prefix (str): A string to add to the beginning of copied filenames to avoid overwrites.
                      If empty, it will use the source folder's name as a prefix.
    """
    print(f"Starting merge process...")
    print(f"Source: '{source_directory}'")
    print(f"Destination: '{destination_directory}'\n")

    # --- 1. Validate Paths ---
    if not os.path.isdir(source_directory):
        print(f"Error: Source directory not found.")
        return
    
    if not os.path.isdir(destination_directory):
        print(f"Destination directory not found. It will be created.")
        os.makedirs(destination_directory)

    # --- 2. Loop Through Source Subfolders ---
    # os.walk is perfect for this, as it goes through the directory tree
    for dirpath, dirnames, filenames in os.walk(source_directory):
        # We only want to process subfolders, not the top-level source directory itself
        if dirpath == source_directory:
            continue
            
        # Get the name of the current subfolder (e.g., 'A', 'B', '1')
        subfolder_name = os.path.basename(dirpath)
        
        # Define the corresponding destination path
        destination_subfolder_path = os.path.join(destination_directory, subfolder_name)
        
        # --- 3. Create Destination Subfolder if Needed ---
        if not os.path.exists(destination_subfolder_path):
            print(f"Creating missing folder: '{destination_subfolder_path}'")
            os.makedirs(destination_subfolder_path)
            
        # --- 4. Copy Files ---
        if not filenames:
            print(f"No files to copy in '{dirpath}'")
            continue

        print(f"\nProcessing '{subfolder_name}': Copying {len(filenames)} files...")
        
        # Determine the prefix for renaming files
        file_prefix = prefix if prefix else f"{os.path.basename(source_directory)}_"

        for filename in filenames:
            source_file_path = os.path.join(dirpath, filename)
            
            # Add a prefix to avoid overwriting files with the same name
            new_filename = f"{file_prefix}{filename}"
            destination_file_path = os.path.join(destination_subfolder_path, new_filename)
            
            try:
                shutil.copy2(source_file_path, destination_file_path)
            except Exception as e:
                print(f"  - Error copying '{filename}': {e}")
        
        print(f"  - Successfully copied files to '{destination_subfolder_path}'")

    print("\n\nMerge process complete! ✅")


# --- HOW TO USE ---

# 1. Define the main folder that contains the subfolders you want to copy FROM.
#    For example, this could be your 'Dataset_2' folder.
source_main_folder = r"C:/Users/hp/Downloads/Sign Language Datasets/ISL2/original_images"

# 2. Define the main folder where you want to copy TO.
#    This will be your 'master_dataset' folder.
destination_main_folder = r"C:/Users/hp/Downloads/Sign Language Datasets/ISL"

# 3. (Optional) Define a prefix for the copied files. If you leave this as "",
#    the script will use the name of the source_main_folder (e.g., "SourceData_").
#    This is highly recommended to avoid name conflicts.
filename_prefix = "dataset2_" 

# 4. Run the function
merge_folders_by_name(source_main_folder, destination_main_folder, filename_prefix)