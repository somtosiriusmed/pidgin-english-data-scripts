import os
import subprocess
from tqdm import tqdm

USERNAME = "crazychristabelle"   # TikTok username (without @)
SAVE_DIR = "tiktok_audios"       # output folder

os.makedirs(SAVE_DIR, exist_ok=True)

def get_videos_and_download_audio(username, save_dir):
    """Downloads audio from all TikTok videos of a user using yt-dlp."""
    profile_url = f"https://www.tiktok.com/@{username}"
    print(f"Fetching and downloading all audios from: {profile_url}")

    # yt-dlp handles pagination automatically
    cmd = [
        "yt-dlp",
        "-I", "1:",                  # download all items
        "-x", "--audio-format", "mp3",  # extract only audio
        "-o", f"{save_dir}/%(id)s.%(ext)s",
        profile_url
    ]

    # show progress nicely
    subprocess.run(cmd)

if __name__ == "__main__":
    get_videos_and_download_audio(USERNAME, SAVE_DIR)
    print(f"\n✅ All audio files saved in '{SAVE_DIR}'")
