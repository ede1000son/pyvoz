import logging

from assistant import VoiceAssistant


def main() -> None:
    """
    Main function to initialize and run the voice assistant.
    """
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )
    assistant = VoiceAssistant()
    assistant.run()


if __name__ == "__main__":
    # Example Usage:
    # 1. Create a folder named 'music' in the same directory as this script.
    # 2. Place some .mp3 files in the 'music' folder.
    # 3. Run this script: python main.py
    # 4. Try saying commands like:
    #    - "Conte uma piada"
    #    - "Que horas são?"
    #    - "Pesquisar sobre o Brasil"
    #    - "Tocar música"
    #    - "Sair"
    main()
