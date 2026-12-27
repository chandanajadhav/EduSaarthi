import os
import base64
import requests
from dotenv import load_dotenv

load_dotenv()

SARVAM_API_KEY = os.getenv("SARVAM_API_KEY")

def text_to_speech(text, language_code="en-IN"):

    url = "https://api.sarvam.ai/text-to-speech"

    headers = {
        "api-subscription-key": SARVAM_API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "text": text,
        "model": "bulbul:v4-flash",
       "target_language_code": language_code,
        "speaker": "simran_en_customer"
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload
    )

    response.raise_for_status()

    data = response.json()

    audio_bytes = base64.b64decode(data["audios"][0])

    return audio_bytes