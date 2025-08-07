import shutil

from fastapi import APIRouter, UploadFile, File

from backend.services.transcription import transcribe_audio

router = APIRouter()

@router.post("/transcribe-audio")
def transcribe_audio_endpoint(file: UploadFile = File(...)):
    audio_path = f"temp/{file.filename}"

    # Save uploaded audio file
    with open(audio_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    transcription = transcribe_audio(audio_path)

    return {
        "message": "Transcription complete",
        "transcript": transcription
    }
