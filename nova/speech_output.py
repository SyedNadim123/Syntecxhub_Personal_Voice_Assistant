"""
Speech Output Module for Nova Voice Assistant
Handles all text-to-speech using the pyttsx3 library (offline, works without internet).
"""

import pyttsx3


class SpeechOutput:
    """Wraps the pyttsx3 engine and provides a clean 'speak' interface."""

    def __init__(self, rate: int = 175, volume: float = 1.0, voice_gender: str = "female"):
        """
        Initialize the TTS engine with custom voice settings.

        Args:
            rate: Words per minute (default 175 — natural human speed).
            volume: Volume level from 0.0 (silent) to 1.0 (max).
            voice_gender: 'male' or 'female' — picks the matching Windows voice.
        """
        self.engine = pyttsx3.init()
        self.engine.setProperty("rate", rate)
        self.engine.setProperty("volume", volume)
        self._set_voice(voice_gender)

    def _set_voice(self, gender: str) -> None:
        """Pick a system voice matching the requested gender."""
        voices = self.engine.getProperty("voices")
        gender = gender.lower()

        for voice in voices:
            if gender in voice.name.lower():
                self.engine.setProperty("voice", voice.id)
                return

        # Fallback: use whatever the default voice is
        print(f"[SpeechOutput] No '{gender}' voice found. Using default.")

    def speak(self, text: str) -> None:
        """Speak the given text aloud."""
        if not text:
            return
        print(f"Nova: {text}")
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except RuntimeError as e:
            print(f"[SpeechOutput Error] {e}")


# Quick self-test — only runs if you execute this file directly
if __name__ == "__main__":
    tts = SpeechOutput()
    tts.speak("Hello Nadim. I am Nova, your personal voice assistant.")
    tts.speak("My speech engine is fully operational.")