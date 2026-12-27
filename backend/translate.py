
import os
import requests
from dotenv import load_dotenv

load_dotenv()

SARVAM_API_KEY = os.getenv("SARVAM_API_KEY")

HEADERS = {
    "api-subscription-key": SARVAM_API_KEY,
    "Content-Type": "application/json"
}


def detect_language(text):
    url = "https://api.sarvam.ai/text-lid"

    response = requests.post(
        url,
        headers=HEADERS,
        json={"input": text}
    )

    response.raise_for_status()

    data = response.json()

    return {
        "language_code": data.get("language_code", "en-IN"),
        "script_code": data.get("script_code", "Latn")
    }


def translate_text(text, source_language, target_language):
    if source_language == target_language:
        return text

    url = "https://api.sarvam.ai/translate"

    payload = {
        "input": text[:1000],
        "source_language_code": source_language,
        "target_language_code": target_language,
        "model": "mayura:v1",
        "mode": "modern-colloquial",
        "output_script": "fully-native"
    }

    response = requests.post(
        url,
        headers=HEADERS,
        json=payload
    )

    response.raise_for_status()

    return response.json()["translated_text"]
