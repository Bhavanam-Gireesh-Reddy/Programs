import os
import ffmpeg

# Input and Output folder paths
input_folder = "C:/Users/hp/Downloads/trimmed_videos"
output_folder = "path/to/webm_folder"

# Ensure output folder exists
os.makedirs(output_folder, exist_ok=True)

# Loop through all MP4 files in the input folder
for filename in os.listdir(input_folder):
    if filename.endswith(".mp4"):
        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + ".webm")

        # Convert using ffmpeg
        ffmpeg.input(input_path).output(output_path, vcodec="libvpx-vp9", acodec="libopus").run()

print("Conversion complete!")