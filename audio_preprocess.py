# Import necessary libraries
import yt_dlp
from moviepy import AudioFileClip

# Define the function to convert mp4 to mp3
def get_webm_from_mp4(youtube_url:str, input_file:str, output_file:str) -> bool:
    try:
        # Step 1: Download the youtube file
        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': 'meeting_audio.%(ext)s',  # Will keep original extension
            'postprocessors': [],          # Skip MP3 conversion
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([youtube_url])

        print("Downloaded audio in original format")

        # Step 2: Convert mp4 to webm format

        # Load audio
        audio_clip = AudioFileClip(input_file)

        # Export as WebM
        audio_clip.write_audiofile(output_file, codec='libvorbis')  # WebM audio uses Vorbis codec
        audio_clip.close()

        print("Converted to audio_meet.webm")
        return True
    
    except Exception as e:
        print("Could not convert to audio_meet.webm")
        print(f"Error: {e}")
        return False