import os
from PIL import Image

# Path to your local dataset
LOCAL_DATA_PATH = "C:/Users/hp/Downloads/Dragers"
OUTPUT_PATH = "C:/Users/hp/Downloads/Converted"  # Where converted images will be saved
os.makedirs(OUTPUT_PATH, exist_ok=True)  # Create the output folder if it doesn't exist

def convert_images_to_jpg(input_folder, output_folder):
    for filename in os.listdir(input_folder):
        input_path = os.path.join(input_folder, filename)

        # Check if it's a file and has an image format
        if os.path.isfile(input_path):
            try:
                # Open the image
                with Image.open(input_path) as img:
                    # Convert image to RGB mode if not already
                    img = img.convert("RGB")
                    
                    # Save image in JPG format
                    output_filename = os.path.splitext(filename)[0] + ".jpg"
                    output_path = os.path.join(output_folder, output_filename)
                    img.save(output_path, "JPEG")
                    print(f"Converted: {filename} -> {output_filename}")
            except Exception as e:
                print(f"Error converting {filename}: {e}")

# Call the function
convert_images_to_jpg(LOCAL_DATA_PATH, OUTPUT_PATH)