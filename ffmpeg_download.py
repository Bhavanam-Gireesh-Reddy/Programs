import os
import ffmpeg
import sys

sys.stdout.reconfigure(encoding='utf-8')

# Folder containing input videos
input_folder = r"C:/Users/hp/Downloads/yt"
# Output folder for trimmed videos
output_folder = r"C:/Users/hp/Downloads/1"
os.makedirs(output_folder, exist_ok=True)

def trim_video():
    file_name = input("Enter the video filename (including extension): ")
    input_path = os.path.join(input_folder, file_name)

    if not os.path.exists(input_path):
        print(f"File not found: {input_path}")
        return

    # Get user input for trimming timestamps
    start_time = input("Enter start time in seconds (e.g., 30 for 30s): ")
    end_time = input("Enter end time in seconds (e.g., 60 for 1 min): ")

    # Validate timestamp input
    try:
        start_time = int(start_time)
        end_time = int(end_time)

        if start_time >= end_time:
            print("Invalid timestamps! Start time must be less than end time.")
            return
    except ValueError:
        print("Invalid input! Please enter timestamps in seconds as numbers.")
        return

    # Define output file path
    output_path = os.path.join(output_folder, f"{os.path.splitext(file_name)[0]}_trimmed.mp4")

    try:
        # Use ffmpeg to trim the video
        ffmpeg.input(input_path, ss=start_time, to=end_time).output(output_path).run(overwrite_output=True)
        print(f"Trimmed video saved: {output_path}")

    except Exception as e:
        print(f"Error trimming {file_name}: {e}")

# Run the function
trim_video()