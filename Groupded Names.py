import os
import pandas as pd
import re

# Set the folder path containing the photos
folder_path = r"C:/Users/hp/Downloads/CCTV Video/Photos"  # Change this to your folder path

# Get all file names
file_names = os.listdir(folder_path)

# Dictionary to store grouped file names
grouped_files = {}

# Regex to detect base name (excluding trailing numbers like _1, _2)
pattern = re.compile(r"^(.*?)(?:_\d+)?(\.\w+)$")  # Matches "filename_1.jpg", "filename_2.png", etc.

for file in file_names:
    match = pattern.match(file)
    if match:
        base_name = match.group(1)  # Extract base name without numbering
        if base_name in grouped_files:
            grouped_files[base_name].append(file)
        else:
            grouped_files[base_name] = [file]

# Convert grouped dictionary to DataFrame
df = pd.DataFrame({"Grouped File Names": ["\n".join(files) for files in grouped_files.values()]})

# Save to Excel without encoding parameter
output_file = os.path.join(folder_path, "file_names.xlsx")

# Use openpyxl or xlsxwriter to avoid the encoding issue
df.to_excel(output_file, index=False, engine='openpyxl')

print(f"Excel file saved at: {output_file}")