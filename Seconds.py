import os
from mutagen import File
 
def get_audio_duration(file_path):
    """
    Returns the duration of the audio file in seconds.
    If the file is unsupported or corrupted, returns 0.
    """
    try:
        audio = File(file_path)
        if audio is None or not hasattr(audio, 'info') or not hasattr(audio.info, 'length'):
            print(f"Unsupported or corrupted file: {file_path}")
            return 0
        return audio.info.length
    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        return 0
 
def calculate_durations(directory):
    """
    Calculates and prints the duration of each audio file in the given directory,
    and the total duration of all audio files.
    """
    total_duration = 0.0
    supported_extensions = ('.mp3', '.wav', '.flac', '.ogg', '.m4a')  # Add other supported formats as needed
 
    for root, _, files in os.walk(directory):
        for file in files:
            if file.lower().endswith(supported_extensions):
                file_path = os.path.join(root, file)
                duration = get_audio_duration(file_path)
                print(f"File: {file_path} | Duration: {duration:.2f} seconds")
                total_duration += duration
 
    print(f"\nTotal duration of all audio files: {total_duration:.2f} seconds")
 
if __name__ == "__main__":
    # Specify the path to your directory containing audio files
    directory = "C:/Users/hp/Downloads/Ai4bharath_punjabi"  # Replace with your directory path
    calculate_durations(directory)