import os
import yt_dlp

# Path to your file with YouTube links (can include channel URLs)
LINKS_FILE = "urls.txt"
# Output folder for MP3 files
OUTPUT_DIR = "downloads"

def is_channel_url(url):
    """Check if URL is a channel/user page"""
    channel_indicators = ['/@', '/channel/', '/user/', '/c/']
    return any(indicator in url for indicator in channel_indicators)

def download_channel_audio(channel_url, output_dir):
    """Download audio from all videos in a channel directly"""
    print(f"📺 Processing channel: {channel_url}")
    
    # Append /videos to get the videos tab
    if '/@' in channel_url and not channel_url.endswith('/videos'):
        channel_url = f"{channel_url}/videos"
    
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(output_dir, "%(title)s.%(ext)s"),
        "postprocessors": [
            {  
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ],
        "quiet": False,
        "ignoreerrors": True,  # Continue on errors
        "playlistend": None,  # Download all videos (no limit)
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(channel_url, download=False)
            if info and 'entries' in info:
                total = len([e for e in info['entries'] if e])
                print(f"✅ Found {total} videos in channel. Starting downloads...")
            ydl.download([channel_url])
    except Exception as e:
        print(f"❌ Error processing channel: {e}")

def download_audio(link, output_dir):
    """Download audio from a single video URL"""
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(output_dir, "%(title)s.%(ext)s"),
        "postprocessors": [
            {  
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ],
        "quiet": False,
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([link])

def main():
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
    
    # Read links from file
    with open(LINKS_FILE, "r", encoding="utf-8") as f:
        links = [line.strip() for line in f if line.strip()]
    
    print(f"🎵 Processing {len(links)} URL(s)...\n")
    
    # Process each link
    for i, link in enumerate(links, 1):
        print(f"\n[{i}/{len(links)}] Processing: {link}")
        
        try:
            if is_channel_url(link):
                # Download entire channel
                download_channel_audio(link, OUTPUT_DIR)
            else:
                # Download single video
                download_audio(link, OUTPUT_DIR)
            print(f"✅ Completed {i}/{len(links)}")
        except Exception as e:
            print(f"❌ Failed to process {link}: {e}")
    
    print(f"\n🎉 Download complete! Files saved to: {OUTPUT_DIR}")

if __name__ == "__main__":
    main()