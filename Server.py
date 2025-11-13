from fastapi import FastAPI
from pydantic import BaseModel
import requests
import json

app = FastAPI()

# Replace this with your actual Gemini API key
GEMINI_API_KEY = "AIzaSyBWSM9wa1c1dV4cXMyT3LCm3clA9jKCJxI"
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"

class ImageRequest(BaseModel):
    image_base64: str
    prompt: str  # You can send extra info or instruction to Gemini

@app.post("/process-image/")
async def process_image(data: ImageRequest):
    # Compose Gemini prompt including your drone image description or instruction
    gemini_payload = {
      "contents": [
        {
          "role": "user",
          "parts": [
            {"text": f"Analyze this image and provide a drone control command. Image data: {data.image_base64[:100]}... Prompt: {data.prompt}"}
          ]
        }
      ]
    }

    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": GEMINI_API_KEY,
    }

    response = requests.post(GEMINI_API_URL, headers=headers, json=gemini_payload)

    if response.status_code == 200:
        res_json = response.json()
        # Extract generated command text
        command = res_json["candidates"][0]["content"]["parts"][0]
        return {"command": command}
    else:
        return {"command": "hover", "error": response.text}
