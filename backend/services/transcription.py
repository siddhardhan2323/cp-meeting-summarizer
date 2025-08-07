from groq import Groq
from backend.config.settings import Settings

def transcribe_audio(audio_path: str) -> str:
    """
    Transcribe audio using Groq Whisper API.
    """

    settings = Settings()
    groq_api_key = settings.GROQ_API_KEY
    transcription_model = settings.TRANSCRIPTION_MODEL
    transcription_temperature = settings.TRANSCRIPTION_TEMPERATURE

    client = Groq(api_key=groq_api_key)

    with open(audio_path, "rb") as file:
        transcription = client.audio.transcriptions.create(
            file=file,
            model=transcription_model,
            prompt="Specify context or spelling",
            response_format="verbose_json",
            timestamp_granularities=["word", "segment"],
            language="en",
            temperature=transcription_temperature,
        )
        return transcription.text
