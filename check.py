import os
import shutil

# Define folder paths
base_path = r"C:\Users\hp\Downloads"
image_folders = {
    "rifle": os.path.join(base_path, "rifle"),
    "pistol": os.path.join(base_path, "pistol"),
    "shotgun": os.path.join(base_path, "shotgun"),
}
annotation_folder = os.path.join(base_path, "labels")

# Create annotation folders
annotation_output = {
    key: os.path.join(base_path, f"{key}_annotations") for key in image_folders
}
for folder in annotation_output.values():
    os.makedirs(folder, exist_ok=True)

# Get all annotation files
annotation_files = os.listdir(annotation_folder)

# Process each image folder
for category, img_folder in image_folders.items():
    image_names = {os.path.splitext(f)[0] for f in os.listdir(img_folder)}  # Get image names (without extension)
    ann_output_folder = annotation_output[category]  # Target annotation folder

    # Move corresponding annotations
    for annotation in annotation_files:
        ann_name, ext = os.path.splitext(annotation)  # Extract annotation name without extension
        if ann_name in image_names:
            src = os.path.join(annotation_folder, annotation)
            dst = os.path.join(ann_output_folder, annotation)
            shutil.move(src, dst)
            print(f"Moved {annotation} -> {ann_output_folder}")

print("Annotations sorted into respective folders!")