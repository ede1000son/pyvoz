import logging
from pathlib import Path
from typing import List

from pydantic import BaseSettings, DirectoryPath, validator


class Settings(BaseSettings):
    """
    Manages application-wide settings using environment variables or defaults.

    Attributes:
        RECOGNIZER_LANG: Language for speech recognition.
        TTS_LANG: Language for text-to-speech synthesis.
        WIKIPEDIA_LANG: Language for Wikipedia searches.
        MUSIC_DIR: Path to the music directory.
        TEMP_VOICE_FILE: Temporary file path for the TTS audio.
        JOKES: A list of jokes for the assistant to tell.
    """

    RECOGNIZER_LANG: str = "pt-BR"
    TTS_LANG: str = "pt"
    WIKIPEDIA_LANG: str = "pt"
    MUSIC_DIR: DirectoryPath = Path("./music")
    TEMP_VOICE_FILE: Path = Path("voice.mp3")
    JOKES: List[str] = [
        "O que o pato falou para a pata? Vem quá!",
        "Por que a velhinha não usa relógio? Porque ela é uma senhora.",
        "Qual é a fórmula da água benta? H Deus O!",
        "O que o pagodeiro foi fazer na igreja? Cantar pá God.",
    ]

    @validator("MUSIC_DIR", pre=True, always=True)
    def validate_music_dir(cls, v: str) -> Path:
        """
        Validates and creates the music directory if it doesn't exist.

        Args:
            v: The path to the music directory.

        Returns:
            A resolved Path object for the music directory.
        """
        path = Path(v)
        if not path.exists():
            logging.warning(f"Music directory '{path}' not found. Creating it.")
            path.mkdir(parents=True, exist_ok=True)
        return path

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
