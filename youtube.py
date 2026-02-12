import yt_dlp
import os

def download_youtube_clip(video_url, start_time, end_time):
    """
    Downloads a YouTube video segment based on given timestamps.
    :param video_url: URL of the YouTube video
    :param start_time: Start time in seconds
    :param end_time: End time in seconds
    """
    ydl_opts = {
        'quiet': True,
        'format': 'mp4',  # Download format
        'outtmpl': '%(title)s.%(ext)s',  # Save with video title
    }
    
    # Extract video info
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(video_url, download=False)
        title = info.get('title', 'video')
        video_id = info.get('id', '')
        output_filename = f"{title}.mp4"
        
        # Download full video first (for clipping)
        ydl.download([video_url])
    
    # Trim the video using ffmpeg
    trimmed_filename = f"{title}_clip.mp4"
    command = f"ffmpeg -i \"{output_filename}\" -ss {start_time} -to {end_time} -c copy \"{trimmed_filename}\""
    os.system(command)
    
    print(f"Clip saved as: {trimmed_filename}")

# Example usage
video_url = input("Enter YouTube video URL: ")
start_time = input("Enter start time (seconds): ")
end_time = input("Enter end time (seconds): ")
download_youtube_clip(video_url, start_time, end_time)