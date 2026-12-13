# Desktop Assistant
A simple, voice-controlled Python desktop assistant that helps automate daily tasks.

## Features
- **Time & Date:** Get the current time or date via voice commands.
- **App Launcher:** Open your favorite applications or files using your voice.
- **Web Search:** Quickly perform Google searches directly from your terminal.
- **Voice-Activated:** Uses `speech_recognition` and `pyttsx3` for interactive feedback.

## Requirements
- Python 3.x
- `pyttsx3`
- `speech_recognition`
- `pyaudio`

## Usage
1. Configure your application paths in `config.py`.
2. Run the assistant using `python main.py`.
3. Say "time", "date", "open [app name]", or "search" to interact with the assistant.
4. Say "stop" to exit the program.
