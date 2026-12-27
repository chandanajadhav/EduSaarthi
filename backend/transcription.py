
import os
import requests
from dotenv import load_dotenv

load_dotenv()

SARVAM_API_KEY = os.getenv("SARVAM_API_KEY")


def speech_to_text(audio_bytes, filename, content_type):

    url = "https://api.sarvam.ai/speech-to-text"

    headers = {
        "api-subscription-key": SARVAM_API_KEY
    }

    # Remove extra codec information from MIME type
    clean_type = (content_type or "audio/webm").split(";")[0].strip()

    files = {
        "file": (
            filename,
            audio_bytes,
            clean_type
        )
    }

    data = {
        "model": "saaras:v4",
        "mode": "transcribe"
    }

    response = requests.post(
        url,
        headers=headers,
        files=files,
        data=data,
        timeout=60
    )

    print("Sarvam status:", response.status_code)
    print("Sarvam response:", response.text)

    response.raise_for_status()

    return response.json()["transcript"]
