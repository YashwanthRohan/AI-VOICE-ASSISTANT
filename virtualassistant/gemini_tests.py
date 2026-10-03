import os
from typing import Literal
from google import genai
from pydantic import BaseModel


class Result(BaseModel):
    action: Literal[
        "OPEN_SPOTIFY",
        "OPEN_YOUTUBE",
        "OPEN_WHATSAPP",
        "OPEN_INSTAGRAM",
        "UNKNOWN"
    ]


client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

interaction = client.interactions.create(
    model="gemini-3.5-flash-lite",
    system_instruction="""
You classify commands for a web assistant.

OPEN_SPOTIFY:
- Spotify
- music
- songs
- music streaming

OPEN_YOUTUBE:
- YouTube
- watching videos
- video platform

OPEN_WHATSAPP:
- WhatsApp
- messaging
- chatting

OPEN_INSTAGRAM:
- Instagram
- posting or viewing photos
- posting pictures
- photo-sharing social media

UNKNOWN:
- anything that does not clearly match one of the four services.

Return only the structured action.
""",
    input="I want to post a picture",
    response_format={
        "type": "text",
        "mime_type": "application/json",
        "schema": Result.model_json_schema()
    },
)

print(interaction.output_text)