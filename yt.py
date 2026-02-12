import pandas as pd
import os
import re
import subprocess

# Load Excel file
file_path = "C:/Users/hp/Downloads/New folder (2)/GR.xlsx"  # Change if necessary
df = pd.read_excel(file_path)

# Ensure the output directory exists
output_dir = "Downloaded_Videos5"
os.makedirs(output_dir, exist_ok=True)

# Function to convert timestamp (e.g., "0:44-0:49") to seconds
def parse_time_range(time_range):
    match = re.match(r"(\d+):(\d+)-(\d+):(\d+)", time_range)
    if match:
        start_min, start_sec, end_min, end_sec = map(int, match.groups())
        start_time = start_min * 60 + start_sec
        end_time = end_min * 60 + end_sec
        return start_time, end_time
    return None, None

# Loop through each video
for index, row in df.iterrows():
    video_url = row["Video_URL"]
    time_range = row["Time Stamp"]

    if pd.isna(video_url) or pd.isna(time_range):
        continue  # Skip if data is missing

    start_time, end_time = parse_time_range(time_range)
    if start_time is None or end_time is None:
        print(f"Skipping invalid time format: {time_range}")
        continue

    # Download video using yt-dlp
    print(f"Downloading: {video_url}")
    video_filename = f"{output_dir}/video_{index}.mp4"
    command = [
        "yt-dlp", "-f", "mp4", "-o", video_filename, video_url
    ]
    subprocess.run(command)

    # Trim the downloaded video using ffmpeg
    trimmed_filename = f"{output_dir}/trimmed_{index}.mp4"
    trim_command = [
        "ffmpeg", "-i", video_filename, "-ss", str(start_time), "-to", str(end_time),
        "-c", "copy", trimmed_filename
    ]
    subprocess.run(trim_command)

    # Remove the original downloaded video after trimming
    os.remove(video_filename)

    print(f"Processed video saved as: {trimmed_filename}")

print("All videos processed!")