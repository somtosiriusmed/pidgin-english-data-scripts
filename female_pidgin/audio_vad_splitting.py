import torch
import torchaudio
import os
from pathlib import Path

# Load Silero VAD
model, utils = torch.hub.load(repo_or_dir='snakers4/silero-vad', model='silero_vad', force_reload=False)
(get_speech_timestamps, save_audio, read_audio, VADIterator, collect_chunks) = utils

# Paths
input_folder = "tiktok_audios"
output_folder = "split_audios"
os.makedirs(output_folder, exist_ok=True)

# Process each MP3
for mp3_file in Path(input_folder).glob("*.mp3"):
    wav = read_audio(str(mp3_file), sampling_rate=16000)
    
    # Get speech timestamps
    speech_timestamps = get_speech_timestamps(wav, model, sampling_rate=16000, 
                                               min_speech_duration_ms=3000,
                                               max_speech_duration_s=5)
    
    # Save each chunk
    for i, timestamp in enumerate(speech_timestamps):
        chunk = wav[timestamp['start']:timestamp['end']]
        output_path = f"{output_folder}/{mp3_file.stem}_chunk_{i}.wav"
        save_audio(output_path, chunk, sampling_rate=16000)
    
    print(f"Processed {mp3_file.name}: {len(speech_timestamps)} chunks")

print("Done!")