import os
import pandas as pd

# Set the folder path containing the videos
folder_path = r"C:/Users/hp/Downloads/CCTV Video/Trimmed"  # Change this to your folder path

# Get all video file names
video_extensions = ('.mp4', '.mkv', '.avi', '.mov', '.flv', '.wmv')  # Add more if needed
video_files = [f for f in os.listdir(folder_path) if f.lower().endswith(video_extensions)]

# Convert to DataFrame
df = pd.DataFrame({"Video File Names": video_files})

# Save to Excel
output_file = os.path.join(folder_path, "video_files.xlsx")
df.to_excel(output_file, index=False, engine='openpyxl')

print(f"Excel file saved at: {output_file}")