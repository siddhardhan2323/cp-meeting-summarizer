import shutil

from fastapi import APIRouter, UploadFile, File

from backend.services.extract_audio import extract_audio


router = APIRouter()

@router.post("/extract-audio")
def extract_audio_endpoint(file: UploadFile = File(...)):
    video_path = f"temp/{file.filename}"
    audio_path = video_path.rsplit(".", 1)[0] + ".mp3"

    # Save uploaded video file
    with open(video_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    audio_output = extract_audio(video_path, audio_path)

    return {
        "message": "Audio extracted successfully",
        "audio_file": audio_output
    }
