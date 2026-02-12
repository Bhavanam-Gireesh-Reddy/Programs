import os
import pandas as pd

# Define folder paths
folders = [
    r"C:/Users/hp/Downloads/Pica_ai Original Videos"
]

# Collect video names
video_names = []

for folder in folders:
    if os.path.exists(folder):
        files = os.listdir(folder)
        video_names.extend(files)

# Create DataFrame
df = pd.DataFrame({"Original Video Name": video_names})

# Save to Excel
output_path = r"C:/Users/hp/Downloads/Pica_ai.xlsx"
df.to_excel(output_path, index=False)

print(f"Excel file saved at: {output_path}")