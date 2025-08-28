import logging
from datetime import datetime
from typing import Optional

from config import settings
from exceptions import AudioRecognitionError, ServiceRequestError
from services import (
    MusicService,
    RecognitionService,
    UtilityService,
    VoiceService,
    WebService,
)


class VoiceAssistant:
    """
    A voice-activated assistant that responds to various commands.
    """

    def __init__(self) -> None:
        """
        Initializes the assistant and its required services.
        """
        self._voice = VoiceService()
        self._recognizer = RecognitionService()
        self._music = MusicService()
        self._web = WebService()
        self._utils = UtilityService()
        self._is_running = True

    def run(self) -> None:
        """
        Starts the main loop of the assistant.
        """
        self._voice.speak("Olá! Como posso ajudar?")
        while self._is_running:
            try:
                command = self._recognizer.get_audio_input()
                if command:
                    self._process_command(command)
            except AudioRecognitionError as e:
                self._voice.speak(str(e))
            except ServiceRequestError as e:
                self._voice.speak(str(e))
                self._is_running = False
            except Exception as e:
                logging.error(f"Um erro inesperado ocorreu: {e}")
                self._voice.speak("Desculpe, algo deu errado.")

    def _process_command(self, command: str) -> None:
        """
        Processes the recognized command and executes the corresponding action.

        Args:
            command: The command string spoken by the user.
        """
        logging.info(f"Comando recebido: {command}")
        if "pesquisar" in command or "procure" in command:
            self._handle_wikipedia_search()
        elif "youtube" in command:
            self._handle_youtube_search()
        elif "piada" in command:
            joke = self._utils.get_random_joke()
            self._voice.speak(joke)
        elif "que horas são" in command:
            now = datetime.now().strftime("%H:%M")
            self._voice.speak(f"Agora são {now}")
        elif "tocar música" in command:
            self._handle_play_music()
        elif "parar música" in command:
            self._music.stop_music()
            self._voice.speak("Música parada.")
        elif "farmácia" in command:
            self._web.find_nearby_pharmacies()
            self._voice.speak("Mostrando farmácias próximas no mapa.")
        elif "sair" in command or "desligar" in command:
            self._voice.speak("Até logo!")
            self._is_running = False
        else:
            self._voice.speak(
                "Comando não reconhecido. Tente 'pesquisar', 'piada' ou 'sair'."
            )

    def _get_follow_up_input(self, prompt: str) -> Optional[str]:
        """
        Asks a follow-up question and captures the user's response.

        Args:
            prompt: The question to ask the user.

        Returns:
            The user's response as a string, or None if it fails.
        """
        self._voice.speak(prompt)
        try:
            return self._recognizer.get_audio_input()
        except (AudioRecognitionError, ServiceRequestError) as e:
            self._voice.speak(str(e))
            return None

    def _handle_wikipedia_search(self) -> None:
        """
        Handles the workflow for a Wikipedia search command.
        """
        query = self._get_follow_up_input("O que você quer que eu pesquise?")
        if query:
            self._voice.speak("De acordo com a Wikipedia...")
            result = self._web.search_wikipedia(query)
            logging.info(f"Resultado da Wikipedia: {result}")
            self._voice.speak(result)

    def _handle_youtube_search(self) -> None:
        """
        Handles the workflow for a YouTube search command.
        """
        keyword = self._get_follow_up_input("O que você quer pesquisar no Youtube?")
        if keyword:
            self._web.search_youtube(keyword)
            self._voice.speak(
                f"Aqui está o que eu encontrei para {keyword} no Youtube."
            )

    def _handle_play_music(self) -> None:
        """
        Handles the workflow for playing music.
        """
        try:
            self._music.play_music()
            self._voice.speak("Tocando música.")
        except FileNotFoundError:
            self._voice.speak(
                f"Não encontrei músicas no diretório {settings.MUSIC_DIR}."
            )
