import os
import shutil

def check_missing_files(root_folder):
    """
    Checks for missing image or label files in a YOLOv7 dataset structure and moves missing files to 'unmatched' folder.
    
    Args:
        root_folder (str): Path to the root folder containing 'train', 'test', 'valid' folders.
    
    Returns:
        None
    """
    subfolders = ['train', 'test', 'valid']  # Ensure subfolders are checked
    unmatched_folder = os.path.join(root_folder, 'unmatched')
    os.makedirs(unmatched_folder, exist_ok=True)

    for subfolder in subfolders:
        folder_path = os.path.join(root_folder, subfolder)
        if not os.path.exists(folder_path):
            print(f"Folder '{folder_path}' not found. Skipping...")
            continue
        
        image_folder = os.path.join(folder_path, 'images')
        label_folder = os.path.join(folder_path, 'labels')

        if not os.path.exists(image_folder) or not os.path.exists(label_folder):
            print(f"Missing 'images' or 'labels' folder in '{subfolder}'. Skipping...")
            continue

        # Collect file basenames without extensions
        image_files = set(os.path.splitext(f)[0] for f in os.listdir(image_folder) if f.lower().endswith(('.jpg', '.png', '.jpeg')))
        label_files = set(os.path.splitext(f)[0] for f in os.listdir(label_folder) if f.lower().endswith('.txt'))

        # Identify missing files
        missing_images = label_files - image_files  # Labels exist but corresponding images are missing
        missing_labels = image_files - label_files  # Images exist but corresponding labels are missing

        print(f"\nChecking '{subfolder}' folder:")
        
        for missing_image in missing_images:
            label_path = os.path.join(label_folder, missing_image + '.txt')
            if os.path.exists(label_path):
                shutil.move(label_path, os.path.join(unmatched_folder, missing_image + '.txt'))
        
        for missing_label in missing_labels:
            image_path = os.path.join(image_folder, missing_label + '.jpg')  # Assuming .jpg; modify if needed
            if os.path.exists(image_path):
                shutil.move(image_path, os.path.join(unmatched_folder, missing_label + '.jpg'))

        if missing_images:
            print(f"  Moved {len(missing_images)} missing labels to '{unmatched_folder}'.")
        else:
            print("  No missing images.")

        if missing_labels:
            print(f"  Moved {len(missing_labels)} missing images to '{unmatched_folder}'.")
        else:
            print("  No missing labels.")
        
        print("  Check complete for this folder.\n")

# Example usage:
root_path = "C:\\Users\\hp\\Downloads\\Swords 2.v2i.yolov7pytorch"  # Ensure this is the root dataset path
check_missing_files(root_path)