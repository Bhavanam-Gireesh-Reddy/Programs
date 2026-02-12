import yt_dlp
from pydub import AudioSegment
import os
import glob

# YouTube video URL
video_url = "https://www.youtube.com/watch?v=me1WAtrOr6M"

# Filenames
expected_filename = "ranveer_allahbadia_full.mp3"
trimmed_audio_file = "ranveer_allahbadia_clip_35s.mp3"

# Define time range
start_time = 131 
end_time = start_time + 32  # Extract 35 seconds

# Download audio from YouTube
ydl_opts = {
    'format': 'bestaudio/best',
    'outtmpl': "ranveer_allahbadia_full.%(ext)s",  # Correct filename handling
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '192',
    }],
}

print("Downloading audio from YouTube...")
with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([video_url])

# Find the actual downloaded file
downloaded_files = glob.glob("ranveer_allahbadia_full*.mp3")
if not downloaded_files:
    print("Error: Audio file not found!")
    exit()

# Get the correct filename
full_audio_file = downloaded_files[0]  # This will pick the correct file

# Load the full audio file
audio = AudioSegment.from_file(full_audio_file, format="mp3")

# Trim the specific 35-second segment
trimmed_audio = audio[start_time * 1000:end_time * 1000]  # Convert to milliseconds

# Export the trimmed clip
trimmed_audio.export(trimmed_audio_file, format="mp3")

print(f"Virat Kohli's 35s audio clip saved as: {trimmed_audio_file}")