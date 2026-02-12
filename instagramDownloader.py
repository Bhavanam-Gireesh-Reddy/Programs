import os
import yt_dlp
import re
import subprocess
import csv


def download_video_yt_dlp(url, output_file):
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',
        'outtmpl': output_file,
        'quiet': False,
        'noplaylist': True,
        'ffmpeg_location':"C:/Users/hp/Downloads/ffmpeg-7.1-essentials_build/ffmpeg-7.1-essentials_build/bin", #'/opt/homebrew/Cellar/ffmpeg/7.1_3/bin/ffmpeg'
        'merge_output_format': 'mp4',
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
    except Exception as e:
        print(f"Error downloading video from {url}: {e}")
        return False
    return True


def extract_status_id(url):
    match = re.search(r'/([A-Za-z0-9_-]+)\.mp4\?', url)
    if match:
        return match.group(1)
    return "unknown_video"


def reencode_video(input_file, output_file):
    command = [
        "C:/Users/hp/Downloads/ffmpeg-7.1-essentials_build/ffmpeg-7.1-essentials_build/bin",
        '-i', input_file,
        '-c:v', 'libx264',
        '-c:a', 'aac',
        '-strict', 'experimental',
        '-preset', 'fast',
        output_file
    ]
    try:
        subprocess.run(command, check=True, shell=True) #subprocess.run(command, check=True)
        print(f"Video re-encoded and saved as {output_file}")
    except subprocess.CalledProcessError as e:
        print(f"Error during re-encoding: {e}")
        return False
    return True


def download_video(url, folder_path):
    video_id = extract_status_id(url)
    output_file_path = os.path.join(folder_path, f'{video_id}.mp4')

    os.makedirs(folder_path, exist_ok=True)

    print(f"Downloading video from {url}...")
    if not download_video_yt_dlp(url, output_file_path):
        return

    if os.path.exists(output_file_path):
        fixed_output_file_path = os.path.join(folder_path, f'{video_id}_fixed.mp4')
        if reencode_video(output_file_path, fixed_output_file_path):
            os.remove(output_file_path)
    else:
        print(f"Failed to download video {url}")


def process_csv(csv_file, folder_path):
    with open(csv_file, newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            video_url = row['videoUrl']
            print(f"Processing video URL: {video_url}")
            download_video(video_url, folder_path)


if __name__ == "__main__":
    csv_file = "C:/Users/hp/Downloads/paskoboyVideoURL.csv"  # Path to your CSV file
    folder_path = r"C:/Users/hp/Downloads/wild.spell_studio"
    process_csv(csv_file, folder_path)