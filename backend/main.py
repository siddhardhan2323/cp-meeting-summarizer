from fastapi import FastAPI
from backend.api import extract_audio, transcribe_audio
import os

app = FastAPI()

# Ensure temp dir exists
os.makedirs("temp", exist_ok=True)

app.include_router(extract_audio.router, prefix="/api", tags=["Audio Extraction"])
app.include_router(transcribe_audio.router, prefix="/api", tags=["Transcription"])
