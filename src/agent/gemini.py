import json
import os

from dotenv import load_dotenv
from google.genai import Client, types
from PIL import Image

from .prompts import AMBULANCE_DETECTION_PROMPT

load_dotenv()

_client = Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = "gemini-2.5-flash"

_GENERATION_CONFIG = types.GenerateContentConfig(
    response_mime_type="application/json",
)


def detectAmbulanceInImage(img: Image.Image) -> dict:
    """
    Send a single PIL Image to Gemini and return a structured
    dict result.

    Args:
        img: A PIL Image object (e.g. a captured frame or JPEG).

    Returns:
        dict with ambulanceDetected set to True or False.
    """
    print(f"Sending image: {img.filename} to Gemini...")

    response = _client.models.generate_content(
        model=MODEL,
        contents=[img, AMBULANCE_DETECTION_PROMPT],
        config=_GENERATION_CONFIG,
    )

    print(f"Received Gemini response: {response.text}")

    raw = response.text
    if raw is None:
        raise RuntimeError("Gemini returned an empty response for image detection.")

    return (json.loads(raw)).get("ambulance_detected", False)
