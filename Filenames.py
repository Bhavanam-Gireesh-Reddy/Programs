import os
import sys
sys.stdout.reconfigure(encoding='utf-8')

def get_file_names(folder_path):
    try:
        file_names = os.listdir(folder_path)
        return file_names
    except FileNotFoundError:
        print("The specified folder does not exist.")
        return []

# Example usage
folder_path = "C:/Users/hp/Downloads/New folder"  # Replace with your folder path
files = get_file_names(folder_path)

# Print file names safely
for file in files:
    print(file.encode("utf-8", "ignore").decode("utf-8"))