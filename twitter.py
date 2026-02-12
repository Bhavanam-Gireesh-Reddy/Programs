import yt_dlp

# List of Twitter video links
twitter_links = [
    "https://youtu.be/OpIPJu8vcjE?si=87gEvl95YMUfovG1",
    "https://youtu.be/tS2B22U4Bms?si=nlhjp9RUqj-Qo51i",
    "https://youtube.com/shorts/i3YalOUCSpU?si=Gyeh9rGPlehv2bFX",
    "https://youtu.be/KD2fPjdltXw?si=H7pEwa7UOxktzuCi",
    "https://youtu.be/4qAwH29Crt0?si=c-m5AX2kJ579QkAA",
    "https://youtu.be/I1HVCg0KBf8?si=GK7I7ETNWNkmFCPX",
    "https://youtu.be/NmFTLyBZFJM?si=LqCHIHTjQbruuJJT",
    "https://youtu.be/nrLcXdcL9fk?si=6HE2pQY-srdoEuyf",
    "https://youtu.be/xw1ZXhpW3U4?si=YGqCgLx1q7nSMXAR",
    "https://youtu.be/vnKE3jCqk2s?si=zxrl1aMMRwPc6Urt",
    "https://youtu.be/fhej9kABoyQ?si=YMwHPLPqoBN0793e",
    "https://youtu.be/ma75d7HGlw0?si=48Y1pvOCFDA4z7QW",
    "https://youtube.com/shorts/-FCkz01PgB0?si=xqE98yRXSqk6k9Iu",
    "https://youtu.be/58JqGuclqng?si=7B_ljX93TZ_ld9A_",
    "https://youtube.com/shorts/wDDeoW9SChU?si=WV69OwMLc_USFzQe",
    "https://youtu.be/vITeVsOr6O4?si=6pDftzq2ioighN48",
    "https://youtu.be/QibnHpnJlxY?si=l1Rd4DH5ZKUudHUy",
    "https://youtube.com/shorts/iXOc65N2ZVg?si=iHlCyUoHVpz26hn7",
    "https://youtu.be/sn8pB_WOHA8?si=s_OcrMv4liDFIJaq",
    "https://youtu.be/YANO4VCut2k?si=da9F8p-cog5kqEi_",
    "https://youtube.com/shorts/CAkPejql9hg?si=1zaGZZ2JfpJH5qjM"

# Replace with actual Twitter video links
]

# Folder where videos will be saved
SAVE_PATH = "C:/Users/hp/Downloads/yt"  # Change this to your desired folder

# yt-dlp options
ydl_opts = {
    'format': 'bestvideo+bestaudio/best',  # Download best quality
    'outtmpl': f'{SAVE_PATH}/%(title)s.%(ext)s',  # Save with title
    'merge_output_format': 'mp4',
    'noplaylist': True,  # Skip playlists
    'quiet': False  # Show download progress
}

# Download videos
with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download(twitter_links)

print("All Twitter videos downloaded successfully!")