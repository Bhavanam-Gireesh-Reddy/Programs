import os
import shutil

# Define source and destination folders
source_folder = r"C:\\Users\\hp\\Downloads\\Gireesh"
destination_folder = r"C:\\Users\\hp\\Downloads\\Filtered_Videos"

# List of filenames to find and copy
files_to_copy = {
    "V_1.mp4", "V_10.mp4", "V_100.mp4", "V_1000.mp4", "V_101.mp4",
    "t_v005_converted.avi", "v001_converted.avi", "t_w006_converted.avi", "w042_converted.avi",
    "fight_0001.mpeg", "fight_0018.mpeg", "fight_0013.mpeg", "fight_0047.mpeg", "fight_0083.mpeg",
    "fight_0091.mpeg", "Abuse001_x264.mp4", "Abuse017_x264.mp4", "Arrest006_x264.mp4",
    "Arrest023_x264.mp4", "Arson009_x264.mp4", "Arson028_x264.mp4", "Assault001_x264.mp4",
    "Assault026_x264.mp4", "Burglary002_x264.mp4", "Burglary006_x264.mp4", "Explosion011_x264.mp4",
    "Explosion041_x264.mp4", "Fighting021_x264.mp4", "Fighting041_x264.mp4", "RoadAccidents008_x264.mp4",
    "RoadAccidents030_x264.mp4", "Robbery008_x264.mp4", "Robbery030_x264.mp4", "Shooting005_x264.mp4",
    "Shooting030_x264.mp4", "Shoplifting001_x264.mp4", "Shoplifting045_x264.mp4", "Stealing006_x264.mp4",
    "Stealing036_x264.mp4", "Vandalism003_x264.mp4", "Vandalism034_x264.mp4",
    "Aggravated Robbery  2000 Block of West 51st Street  JB216630.mp4",
    "Armed Robberies  12th, 14th, 18th, and 19th Districts  Pattern #24-CWP-014(A).mp4",
    "Armed Robberies  17th District  July 28, 2024  Pattern # P24-5-043_1.mp4",
    "Armed Robberies  24th District  JH53314, JH459976, JH461182, JH470288, JH471173, JH473634_2.mp4",
    "Criminal Damage  1000 Block of West 32nd St.  November 8, 2020  JD424892.mp4",
    "MURDER  43 N. Homan  HV402288.mp4", "Murder  4321 W. 25th Place  HX410692.mp4",
    "Seeking Information on Murder of CPD Officer  3100 Block of West 56th St  4212024  RD#JH233211.mp4",
    "Shooting - Aggravated Battery  229 S. Western  Case HX366025.mp4"
}

# Create destination folder if it doesn't exist
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

# Walk through all directories and subdirectories
files_found = 0
for root, _, files in os.walk(source_folder):
    for file in files:
        if file in files_to_copy:
            src_path = os.path.join(root, file)
            dest_path = os.path.join(destination_folder, file)
            
            shutil.copy2(src_path, dest_path)
            print(f"Copied: {file} from {root}")
            files_found += 1

print(f"File copying completed. {files_found} files copied.")