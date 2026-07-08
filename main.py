"""
Nova - Personal Voice Assistant
Main entry point.

Listens for voice commands via the microphone, routes them through
the command handler, and speaks responses aloud.
Type 'text' at startup if you want to use keyboard input instead
(useful for debugging or if the mic isn't available).
"""

import sys

from nova.command_handler import CommandHandler
from nova.speech_input import SpeechInput
from nova.speech_output import SpeechOutput


def print_banner():
    """Print a nice welcome banner in the terminal."""
    print("=" * 55)
    print("            NOVA - Personal Voice Assistant")
    print("=" * 55)
    print("Sample commands you can speak:")
    print("  - hello")
    print("  - what's the time")
    print("  - today's date")
    print("  - search for machine learning")
    print("  - open youtube")
    print("  - goodbye  (to exit)")
    print("=" * 55)


def get_input_mode() -> str:
    """Ask the user whether to run in voice or text mode."""
    print("\nInput mode: [1] Voice (mic)   [2] Text (keyboard)")
    choice = input("Choose 1 or 2 (default 1): ").strip()
    return "text" if choice == "2" else "voice"


def main():
    """Run Nova's main conversation loop."""
    print_banner()
    mode = get_input_mode()

    tts = SpeechOutput()
    handler = CommandHandler()
    listener = SpeechInput() if mode == "voice" else None

    tts.speak("Hello Nadim. I am Nova. How can I help you today?")

    running = True
    while running:
        try:
            if mode == "voice":
                command = listener.listen()
                if not command:
                    # Nothing heard — loop back and listen again
                    continue
            else:
                command = input("\nYou: ").strip()
        except (KeyboardInterrupt, EOFError):
            print()
            tts.speak("Shutting down. Goodbye.")
            break

        response, keep_going = handler.handle(command)
        tts.speak(response)
        running = keep_going

    sys.exit(0)


if __name__ == "__main__":
    main()