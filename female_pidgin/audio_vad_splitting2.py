import torch
import torchaudio
import os
from pathlib import Path

# Load Silero VAD
print("Loading Silero VAD model...")
model, utils = torch.hub.load(repo_or_dir='snakers4/silero-vad', model='silero_vad', force_reload=False)
(get_speech_timestamps, save_audio, read_audio, VADIterator, collect_chunks) = utils

# Paths
input_folder = "tiktok_audios"
output_folder = "splitted_audios"
os.makedirs(output_folder, exist_ok=True)

# VAD parameters
MIN_SPEECH_DURATION_MS = 3000  # Minimum 3 seconds
MAX_SPEECH_DURATION_S = 5      # Maximum 5 seconds
MIN_SILENCE_DURATION_MS = 300  # Minimum silence between speech segments
THRESHOLD = 0.5                # Speech probability threshold

# Process each MP3
mp3_files = list(Path(input_folder).glob("*.mp3"))

if not mp3_files:
    print(f"No MP3 files found in '{input_folder}' folder!")
else:
    print(f"Found {len(mp3_files)} MP3 files to process\n")
    
    total_chunks = 0
    
    for mp3_file in mp3_files:
        try:
            print(f"Processing: {mp3_file.name}")
            
            # Read audio and convert to 16kHz
            wav = read_audio(str(mp3_file), sampling_rate=16000)
            
            # Get speech timestamps
            speech_timestamps = get_speech_timestamps(
                wav, 
                model, 
                sampling_rate=16000,
                min_speech_duration_ms=MIN_SPEECH_DURATION_MS,
                max_speech_duration_s=MAX_SPEECH_DURATION_S,
                min_silence_duration_ms=MIN_SILENCE_DURATION_MS,
                threshold=THRESHOLD
            )
            
            if not speech_timestamps:
                print(f"  ⚠ No speech detected in {mp3_file.name}")
                continue
            
            # Save each chunk
            for i, timestamp in enumerate(speech_timestamps):
                chunk = wav[timestamp['start']:timestamp['end']]
                
                # Calculate duration
                duration = (timestamp['end'] - timestamp['start']) / 16000
                
                output_path = f"{output_folder}/{mp3_file.stem}_chunk_{i:03d}.wav"
                save_audio(output_path, chunk, sampling_rate=16000)
                
                print(f"  ✓ Chunk {i+1}/{len(speech_timestamps)}: {duration:.2f}s -> {Path(output_path).name}")
            
            total_chunks += len(speech_timestamps)
            print(f"  Extracted {len(speech_timestamps)} chunks\n")
            
        except Exception as e:
            print(f"  ✗ Error processing {mp3_file.name}: {str(e)}\n")
            continue
    
    print(f"{'='*50}")
    print(f"Processing complete!")
    print(f"Total chunks extracted: {total_chunks}")
    print(f"Output folder: {output_folder}")