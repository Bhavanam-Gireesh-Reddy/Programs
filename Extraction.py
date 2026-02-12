import os
import zipfile
import shutil

# Define paths
zip_path = "D:/hindi.zip"  # Update with your actual zip file path
extract_folder = "hindi_extracted"
output_folder = "selected_audios"

# Extract ZIP file
with zipfile.ZipFile(zip_path, 'r') as zip_ref:
    zip_ref.extractall(extract_folder)

# Create an output folder
os.makedirs(output_folder, exist_ok=True)

# Get a list of audio and transcript files
audio_extensions = (".wav", ".mp3", ".flac")
transcript_extensions = (".txt", ".srt")

audio_files = sorted([f for f in os.listdir(extract_folder) if f.endswith(audio_extensions)])
transcript_files = sorted([f for f in os.listdir(extract_folder) if f.endswith(transcript_extensions)])

# Select 1200 files (assuming they are in the same order)
selected_audios = audio_files[:1200]
selected_transcripts = transcript_files[:1200]

# Move the selected files to output folder
for file in selected_audios + selected_transcripts:
    shutil.move(os.path.join(extract_folder, file), os.path.join(output_folder, file))

print(f"Successfully extracted and moved {len(selected_audios)} audio and {len(selected_transcripts)} transcript files.")