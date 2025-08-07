from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    GROQ_API_KEY: str
    TRANSCRIPTION_MODEL: str
    TRANSCRIPTION_TEMPERATURE: int

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
