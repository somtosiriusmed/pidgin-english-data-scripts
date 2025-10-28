# import os
# import shutil
# from google import genai

# # Initialize Gemini client
# client = genai.Client()

# # Directories
# DOWNLOADS_DIR = "downloads"
# MALE_DIR = "male"
# FEMALE_DIR = "female"

# # Create output directories if not exist
# os.makedirs(MALE_DIR, exist_ok=True)
# os.makedirs(FEMALE_DIR, exist_ok=True)

# # Supported audio formats
# SUPPORTED_EXTS = (".mp3", ".wav", ".flac", ".ogg", ".aac", ".aiff")

# def classify_speaker_gender(file_path):
#     """Uses Gemini to determine if audio speaker is male or female."""
#     try:
#         audio_file = client.files.upload(file=file_path)
#         prompt = (
#             "Listen carefully to this audio and tell me only whether the speaker is male or female. "
#             "If multiple speakers are present, respond with the dominant one. "
#             "Respond with only one word: 'male' or 'female'."
#         )

#         response = client.models.generate_content(
#             model="gemini-2.5-flash",
#             contents=[prompt, audio_file]
#         )

#         answer = response.text.strip().lower()
#         if "female" in answer:
#             return "female"
#         elif "male" in answer:
#             return "male"
#         else:
#             print(f"⚠️ Could not determine gender for {file_path}: {answer}")
#             return None
#     except Exception as e:
#         print(f"❌ Error processing {file_path}: {e}")
#         return None

# def process_audio_files():
#     for filename in os.listdir(DOWNLOADS_DIR):
#         if filename.lower().endswith(SUPPORTED_EXTS):
#             file_path = os.path.join(DOWNLOADS_DIR, filename)
#             print(f"🎧 Processing {filename}...")
            
#             gender = classify_speaker_gender(file_path)
#             if gender == "male":
#                 shutil.copy(file_path, os.path.join(MALE_DIR, filename))
#                 print(f"✅ {filename} → male/")
#             elif gender == "female":
#                 shutil.copy(file_path, os.path.join(FEMALE_DIR, filename))
#                 print(f"✅ {filename} → female/")
#             else:
#                 print(f"❌ Skipped {filename} (undetermined)")

# if __name__ == "__main__":
#     process_audio_files()



import os
import shutil
from google import genai

# Initialize Gemini client
client = genai.Client()

# Directories
DOWNLOADS_DIR = "my_audio"
MALE_DIR = "male"
FEMALE_DIR = "female"

os.makedirs(MALE_DIR, exist_ok=True)
os.makedirs(FEMALE_DIR, exist_ok=True)

SUPPORTED_EXTS = (".mp3", ".wav", ".flac", ".ogg", ".aac", ".aiff")

def extract_text_from_response(response):
    """Safely extract text from Gemini API response."""
    try:
        if hasattr(response, "text") and response.text:
            return response.text.strip()
        # Fallback (sometimes model output is nested)
        elif hasattr(response, "candidates") and response.candidates:
            for cand in response.candidates:
                if hasattr(cand, "content") and hasattr(cand.content, "parts"):
                    for part in cand.content.parts:
                        if getattr(part, "text", None):
                            return part.text.strip()
        return None
    except Exception as e:
        print(f"⚠️ Error parsing response: {e}")
        return None

def classify_speaker_gender(file_path):
    """Uses Gemini to determine speaker gender."""
    try:
        audio_file = client.files.upload(file=file_path)

        prompt = (
            "Listen carefully to this audio and tell me only whether the speaker is male or female. "
            "If multiple speakers are present, respond with the dominant one. "
            "Respond with only one word: 'male' or 'female'."
        )

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[prompt, audio_file]
        )

        answer = extract_text_from_response(response)
        if not answer:
            print(f"⚠️ No valid text in response for {file_path}")
            return None

        answer = answer.lower()
        if "female" in answer:
            return "female"
        elif "male" in answer:
            return "male"
        else:
            print(f"⚠️ Could not classify gender for {file_path}: {answer}")
            return None

    except Exception as e:
        print(f"❌ Error processing {file_path}: {e}")
        return None

def process_audio_files():
    for filename in os.listdir(DOWNLOADS_DIR):
        if filename.lower().endswith(SUPPORTED_EXTS):
            file_path = os.path.join(DOWNLOADS_DIR, filename)
            print(f"🎧 Processing {filename}...")
            
            gender = classify_speaker_gender(file_path)
            if gender == "male":
                shutil.copy(file_path, os.path.join(MALE_DIR, filename))
                print(f"✅ {filename} → male/")
            elif gender == "female":
                shutil.copy(file_path, os.path.join(FEMALE_DIR, filename))
                print(f"✅ {filename} → female/")
            else:
                print(f"❌ Skipped {filename} (undetermined)")

if __name__ == "__main__":
    process_audio_files()
