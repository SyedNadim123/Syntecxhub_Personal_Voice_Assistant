# Nova - Personal Voice Assistant

Nova is a personal voice assistant written in Python. It listens for spoken commands through your microphone, understands them using rule-based intent detection, and responds out loud through your speakers. When you ask it to look something up, it opens your browser and runs the search for you.

This project was built as Task 4 of the Syntecxhub Artificial Intelligence Internship. The goal was to combine speech recognition, text to speech, and simple rule based logic into a small but complete end to end assistant with a clean, modular codebase.

## What it can do

Right now, Nova recognises a handful of everyday commands and responds appropriately:

- Greeting phrases like "hello" or "hi"
- Asking for the current time
- Asking for today's date
- Searching Google for a topic
- Opening YouTube or searching for a video
- Saying goodbye to end the conversation

If Nova hears something it does not recognise, it responds politely instead of crashing or ignoring you. The same applies when the microphone hears background noise, the speech is unclear, or there is no internet connection to reach the recognition service.

## How it is built

The project is organised into small, single purpose modules so each part can be tested and extended on its own.

```
Syntecxhub_Personal_Voice_Assistant/
    nova/
        __init__.py
        speech_input.py        Microphone listening and speech to text
        speech_output.py       Text to speech responses
        command_handler.py     Rule based intent detection
    main.py                    Entry point and conversation loop
    requirements.txt
    .gitignore
    README.md
```

Each module in the nova package is a self contained class. Every file also has its own small self test at the bottom, so you can run any single module directly to check that it works in isolation before wiring everything together in main.py.

## Technologies used

Nova is written in Python 3.10 and relies on a small set of well maintained libraries.

- SpeechRecognition, which sends microphone audio to the Google Web Speech API and receives the transcribed text
- pyttsx3, which handles text to speech offline using the operating system's built in voices
- PyAudio, which provides the microphone input layer that SpeechRecognition depends on
- The standard library webbrowser module, which opens Google and YouTube searches in your default browser

An internet connection is required for speech recognition, but the spoken responses work fully offline.

## Getting started

The instructions below assume you already have Python 3.10 or newer installed and a working microphone. The commands work on Windows, macOS, and Linux with small differences noted where relevant.

First, clone the repository and move into the project folder.

```bash
git clone https://github.com/SyedNadim123/Syntecxhub_Personal_Voice_Assistant.git
cd Syntecxhub_Personal_Voice_Assistant
```

Next, create and activate a virtual environment. This keeps Nova's dependencies isolated from the rest of your system.

```bash
python -m venv venv
```

On Windows, activate it with:

```bash
venv\Scripts\activate
```

On macOS or Linux:

```bash
source venv/bin/activate
```

Once the virtual environment is active, install the dependencies.

```bash
pip install -r requirements.txt
pip install pyaudio
```

A short note on PyAudio. On modern Python versions and pip, the plain command above usually works because pip finds a pre built wheel automatically. If it fails on Windows with a Visual C++ error, install pipwin first and use it to install PyAudio:

```bash
pip install pipwin
pipwin install pyaudio
```

## Running Nova

Once everything is installed, start the assistant from the project root.

```bash
python main.py
```

Nova will greet you and ask which input mode you would like to use. Choose option one for voice input using your microphone, or option two for text input from the keyboard. Text mode is useful for demos or when you are testing on a machine without a good microphone.

After the mode is chosen, speak or type your command. Nova will process it, speak the response, and continue listening until you say goodbye.

## Testing individual modules

Because every module contains its own self test, you can run any of them directly to verify it works before running the whole assistant.

To test the text to speech engine:

```bash
python nova/speech_output.py
```

To test the microphone and speech recognition:

```bash
python nova/speech_input.py
```

To test the command handler with a set of sample phrases:

```bash
python nova/command_handler.py
```

This is helpful during development. If something breaks, you can quickly narrow down which layer is responsible instead of debugging the whole loop.

## What could come next

Nova is intentionally small and easy to extend. A few natural next steps would be adding a Wikipedia lookup command, a weather report using an external API, a jokes command, a wake word so you do not have to keep pressing enter, and eventually replacing the rule based fallback with a language model for open ended conversation. The modular design means each of these can be added as its own file in the nova package without touching the existing code.

## Author

Syed Nadimul Haque  


## Acknowledgements

Built as part of the Syntecxhub Artificial Intelligence Internship. Thanks to the Syntecxhub team for structuring the internship around practical, hands on projects that go beyond tutorials.
