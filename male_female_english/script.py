import yt_dlp
import os

def download_channel_audio(channel_url, output_path='downloads', audio_format='mp3'):
    """
    Downloads all audio from a given YouTube channel URL.

    Args:
        channel_url (str): The URL of the YouTube channel.
        output_path (str): The directory to save the downloaded audio files.
        audio_format (str): The desired audio format (e.g., 'mp3', 'm4a', 'flac').
    """
    if not os.path.exists(output_path):
        os.makedirs(output_path)

    ydl_opts = {
        'format': 'bestaudio/best',
        'extractaudio': True,
        'audioformat': audio_format,
        'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': audio_format,
            'preferredquality': '192', # You can adjust audio quality here
        }],
        'ignoreerrors': True, # Continue downloading even if some videos fail
        'download_archive': os.path.join(output_path, 'downloaded_audio.txt'), # Prevents re-downloading
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            ydl.download([channel_url])
            print(f"Successfully downloaded audio from channel: {channel_url} to {output_path}")
        except Exception as e:
            print(f"An error occurred during download: {e}")

if __name__ == "__main__":
    youtube_channel_url = input("Enter the YouTube channel URL: ")
    destination_folder = input("Enter the destination folder for audio (e.g., 'MyChannelAudio'): ")
    
    download_channel_audio(youtube_channel_url, output_path=destination_folder)