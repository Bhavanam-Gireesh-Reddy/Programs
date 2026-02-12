import os
import shutil
import sys

# Set the console encoding to UTF-8 (for Windows)
sys.stdout.reconfigure(encoding='utf-8')

# Set the source folder where the videos are currently stored
source_folder = "C:/Users/hp/Downloads/New folder"

# Set the destination folder where the selected videos will be copied/moved
destination_folder = "C:/Users/hp/Downloads/videos"

# Ensure the destination folder exists
os.makedirs(destination_folder, exist_ok=True)

# List of video file names to move/copy
video_files = [
    "Scammers PANIC After I Tell Them Their REAL Names.mp4",
    "Scammers PANIC When I Speak Through Their CCTV Cameras!.mp4",
    "See What She Did😲😱 ｜ Thief Caught Red Handed by Brave Women ｜ Social Awareness Video ｜ Eye Cam.mp4",
    "See What This Man Did For Women Necklace at Bus Stop ｜ Women Necklace😲😱.mp4",
    "Take Care..!🙏🙏 Look At This Barber What He Did When A Customer Arrive To His Salon #awareness.mp4",
    "They Did This..!😲😲 An Unbelievable Act Of This Police Men Is Impressive ｜  #awareness #restaurant.mp4",
    "THIS IS HEART MELTING.😢｜Look at How She Has Ruined This Potters⧸Potmaker Livelihood ｜Pottery Making.mp4",
    "THIS WAS UNEXPECTED😲😱 ｜ Salute to These Girls ｜ Social Awareness Video ｜ 3rd Eye ｜ IdeasFactory.mp4",
    "vishal mega mart Dhanbad catch lady gang thief 🧐🧐😯😯.mp4",
    "Wait For The Police Entry ｜ Be Careful At Bus Stops ｜ Don't believe Strangers ｜ Public Awareness.mp4",
    "WHAT SHE IS DOING WITH THE ELECTRICIAN 👀😱｜ Caught Cheating ｜ Social Awareness Video ｜ Eye Focus.mp4",
    "WHAT SHE IS DOING WITH YOUNG MAN ｜ Husband Caught Cheating Wife ｜ Social Awareness Video ｜ Eye Focus.mp4",
    "WHAT THEY DID ON THE ROAD ｜ Helping Girl in Period ｜ Humanity Restored ｜ Awareness Video ｜ Eye Focus.mp4",
    "white shirt aur red tshirt wala 500 dekar phir le leta hai aur dukandar ko pata bhi nahi chalta hai.mp4",
    "আখতারুজ্জামান সেন্টার, রমজানের বিক্রয় সময় 💟 Sell time🌹🌹#satisfying #virals.mp4",
    "চালাক চোর ｜ রহস্য টিউব ｜ অজানা পৃথিবী ｜ Rohosso Tube ｜ mayajaal ｜ sreemoyee.mp4",
    "দেখোন কি ভাবে দোকান থেকে চুরি হয় @akash 404.mp4",
    "বিকাশ প্রতারক নতুন কৌশলে। সিসিটিভি ক্যামেরা দিয়েও ধরা সম্ভব না.mp4",
    "মোবাইল চোর #ভাইরাল #চারাবাগ #funny.mp4",
    "ലഹരിയിൽ എത്തിയ യുവാവ് വരാപ്പുഴയിലെ സൂപ്പർ മാർക്കറ്റിൽ നാശനഷ്ടം ഉണ്ടാക്കി.mp4",
]

# Move or copy each file to the new folder
for file in video_files:
    source_path = os.path.join(source_folder, file)
    destination_path = os.path.join(destination_folder, file)

    if os.path.exists(source_path):
        shutil.move(source_path, destination_path)  # Use shutil.copy if you want to copy instead of move
        print(f"Moved: {file}")
    else:
        print(f"File not found: {file}")

print("Process completed.")