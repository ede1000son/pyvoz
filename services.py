import logging
import os
import random
import webbrowser
from typing import List

import playsound
import speech_recognition as sr
import wikipedia
from gtts import gTTS
from pygame import mixer

from config import settings
from exceptions import AudioRecognitionError, ServiceRequestError


class VoiceService:
    """
    Handles text-to-speech (TTS) conversion and playback.
    """

    def speak(self, text: str) -> None:
        """
        Converts text to speech and plays the audio.

        Args:
            text: The text to be spoken.
        """
        try:
            tts = gTTS(text=text, lang=settings.TTS_LANG)
            if settings.TEMP_VOICE_FILE.exists():
                os.remove(settings.TEMP_VOICE_FILE)
            tts.save(str(settings.TEMP_VOICE_FILE))
            playsound.playsound(str(settings.TEMP_VOICE_FILE))
        except Exception as e:
            logging.error(f"Failed to speak text '{text}': {e}")


class RecognitionService:
    """
    Handles speech-to-text (STT) recognition.
    """

    def __init__(self) -> None:
        """
        Initializes the speech recognizer.
        """
        self._recognizer = sr.Recognizer()
        self._microphone = sr.Microphone()

    def get_audio_input(self) -> str:
        """
        Listens for audio input from the microphone and recognizes it.

        Raises:
            AudioRecognitionError: If the audio could not be understood.
            ServiceRequestError: If the recognition service is unavailable.

        Returns:
            The recognized text in lowercase.
        """
        with self._microphone as source:
            logging.info("Ajustando para o ruído ambiente...")
            self._recognizer.adjust_for_ambient_noise(source, duration=1)
            logging.info("Estou ouvindo...")
            audio = self._recognizer.listen(source)

        try:
            said = self._recognizer.recognize_google(
                audio, language=settings.RECOGNIZER_LANG
            )
            logging.info(f"Você disse: {said}")
            return said.lower()
        except sr.UnknownValueError:
            raise AudioRecognitionError("Desculpe, eu não entendi.")
        except sr.RequestError:
            raise ServiceRequestError("Desculpe, o serviço não está disponível.")


class MusicService:
    """
    Manages music playback.
    """

    def __init__(self) -> None:
        """
        Initializes the pygame mixer.
        """
        mixer.init()

    def play_music(self) -> None:
        """
        Plays the first music file found in the configured music directory.
        """
        songs = self._get_song_list()
        if not songs:
            logging.warning("Nenhuma música encontrada no diretório.")
            raise FileNotFoundError("Nenhuma música encontrada no diretório.")
        song_path = os.path.join(settings.MUSIC_DIR, songs[0])
        mixer.music.load(song_path)
        mixer.music.play()
        logging.info(f"Tocando: {songs[0]}")

    def stop_music(self) -> None:
        """
        Stops the currently playing music.
        """
        mixer.music.stop()
        logging.info("Música parada.")

    def _get_song_list(self) -> List[str]:
        """
        Retrieves a list of playable music files from the music directory.

        Returns:
            A list of song filenames.
        """
        try:
            return [
                f
                for f in os.listdir(settings.MUSIC_DIR)
                if f.endswith((".mp3", ".wav", ".ogg"))
            ]
        except FileNotFoundError:
            logging.error(f"Diretório de músicas não encontrado: {settings.MUSIC_DIR}")
            return []


class WebService:
    """
    Handles interactions with web services like Wikipedia and web browser.
    """

    def __init__(self) -> None:
        """
        Sets the language for the Wikipedia service.
        """
        wikipedia.set_lang(settings.WIKIPEDIA_LANG)

    def search_youtube(self, query: str) -> None:
        """
        Opens YouTube with the specified search query.

        Args:
            query: The term to search for on YouTube.
        """
        url = f"https://www.youtube.com/results?search_query={query}"
        self._open_url(url)

    def search_wikipedia(self, query: str) -> str:
        """
        Searches Wikipedia for a summary of the query.

        Args:
            query: The term to search for on Wikipedia.

        Returns:
            A summary from Wikipedia or an error message.
        """
        try:
            return wikipedia.summary(query, sentences=3)
        except wikipedia.exceptions.PageError:
            return f"Desculpe, não encontrei resultados para {query}."
        except wikipedia.exceptions.DisambiguationError:
            return f"{query} é muito vago, por favor seja mais específico."

    def find_nearby_pharmacies(self) -> None:
        """
        Opens Google Maps to search for nearby pharmacies.
        """
        url = "https://www.google.com/maps/search/farmácias+próximas"
        self._open_url(url)

    def _open_url(self, url: str) -> None:
        """
        Opens a URL in the default web browser.

        Args:
            url: The URL to open.
        """
        try:
            webbrowser.get().open(url)
            logging.info(f"Abrindo URL: {url}")
        except webbrowser.Error as e:
            logging.error(f"Não foi possível abrir o navegador: {e}")


class UtilityService:
    """
    Provides miscellaneous utility functions.
    """

    def get_random_joke(self) -> str:
        """
        Selects a random joke from the configured list.

        Returns:
            A random joke string.
        """
        return random.choice(settings.JOKES)
