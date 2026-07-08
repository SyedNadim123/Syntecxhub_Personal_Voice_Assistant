"""
Speech Input Module for Nova Voice Assistant
Handles microphone listening and converts speech to text using Google's
free Web Speech API (via the SpeechRecognition library).
"""

import speech_recognition as sr


class SpeechInput:
    """Listens on the microphone and returns transcribed text."""

    def __init__(self, energy_threshold: int = 300, pause_threshold: float = 0.8):
        """
        Set up the recognizer and microphone.

        Args:
            energy_threshold: Below this, audio is treated as silence.
                              Higher values = only louder speech triggers listening.
            pause_threshold: Seconds of silence that mark the end of a phrase.
        """
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = energy_threshold
        self.recognizer.pause_threshold = pause_threshold
        self.recognizer.dynamic_energy_threshold = True
        self.microphone = sr.Microphone()

        # Calibrate for background noise once at startup
        with self.microphone as source:
            print("[SpeechInput] Calibrating for ambient noise. Please stay quiet...")
            self.recognizer.adjust_for_ambient_noise(source, duration=1.0)
            print("[SpeechInput] Calibration complete.")

    def listen(self, timeout: int = 5, phrase_time_limit: int = 8) -> str:
        """
        Listen for a single spoken phrase and return it as text.

        Args:
            timeout: Seconds to wait for speech to start.
            phrase_time_limit: Max seconds of speech to record.

        Returns:
            The transcribed text (lowercase), or an empty string on error.
        """
        with self.microphone as source:
            print("Listening...")
            try:
                audio = self.recognizer.listen(
                    source,
                    timeout=timeout,
                    phrase_time_limit=phrase_time_limit,
                )
            except sr.WaitTimeoutError:
                print("[SpeechInput] Listen timed out — no speech detected.")
                return ""

        print("Recognizing...")
        try:
            text = self.recognizer.recognize_google(audio)
            print(f"You said: {text}")
            return text.lower()
        except sr.UnknownValueError:
            print("[SpeechInput] Couldn't understand the audio.")
            return ""
        except sr.RequestError as e:
            print(f"[SpeechInput] Google API error: {e}")
            return ""


# Self-test
if __name__ == "__main__":
    listener = SpeechInput()
    print("Say something in 5 seconds...")
    text = listener.listen()
    if text:
        print(f"Transcribed: '{text}'")
    else:
        print("Nothing captured.")