import yt_dlp

def download_youtube_audio(video_url):
    # Configuration options for yt-dlp
    ydl_opts = {
        'format': 'bestaudio/best',  # Select the best quality audio
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',  # You can change this to 'm4a' or 'wav'
            'preferredquality': '192',
        }],
        'outtmpl': '%(title)s.%(ext)s',  # Save file as the video title
        'quiet': False,                 # Set to True to suppress console output
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Starting download: {video_url}")
            ydl.download([video_url])
            print("\nDownload completed successfully!")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # URL of the DSA Lecture video
    url = "https://youtu.be/a2B69vCtjOU"
    download_youtube_audio(url)