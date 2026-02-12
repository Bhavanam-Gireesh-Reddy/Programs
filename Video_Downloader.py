import os
import re
import yt_dlp
import pandas as pd

def sanitize_filename(name):
    """
    Remove or replace characters not allowed in filenames.
    """
    return re.sub(r'[\\/:*?"<>|]', '', name)

def get_unique_filename(base_filename, output_folder, extension=".mp4"):
    """
    Returns a unique filename within the output_folder.
    If a file with the same name exists, a counter is appended.
    """
    candidate = os.path.join(output_folder, f"{base_filename}{extension}")
    counter = 1
    while os.path.exists(candidate):
        candidate = os.path.join(output_folder, f"{base_filename}_{counter}{extension}")
        counter += 1
    return candidate

def download_video_yt_dlp(url, output_file):
    ydl_opts = {
        'format': 'best',
        'outtmpl': output_file,
        'quiet': False,
        'noplaylist': True
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
    except Exception as e:
        print(f"Error downloading {url}: {e}")
        return False
    return True

def process_videos_from_excel(excel_file, output_folder):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    try:
        df = pd.read_excel(excel_file, engine="openpyxl")
    except Exception as e:
        print(f"Error reading Excel file: {e}")
        return

    for index, row in df.iterrows():
        url = str(row["X Links"]).strip()
        
        if not url or url.lower() == 'nan':
            print(f"Skipping row {index + 1} due to missing URL")
            continue
        
        sanitized_title = f"Video_{index + 1}"
        output_file = get_unique_filename(sanitized_title, output_folder)
        
        print(f"Processing video {index + 1}: {url}")
        
        if not download_video_yt_dlp(url, output_file):
            print(f"Failed to download video {index + 1} from URL: {url}")

if __name__ == "__main__":
    excel_file = r"C:\\Users\\hp\\Downloads\\LiquarBottles.xlsx"
    output_folder = r"C:\\Users\\hp\\Downloads\\LiquarBottles"
    
    process_videos_from_excel(excel_file, output_folder)