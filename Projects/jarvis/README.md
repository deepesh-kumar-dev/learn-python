# Jarvis - Voice Assistant

A small voice assistant that listens through the microphone, opens websites on voice commands and replies with voice.

## Files

| File | Description |
| --- | --- |
| `listen.py` | Records a short phrase from the microphone and converts it to text using Google's free speech recognition API. |
| `speak.py` | Speaks text out loud using offline text to speech (`pyttsx3`). |
| `main.py` | Entry point. Waits for the wake word and runs the matching command. |

## How it works

1. Run the program and stay quiet for a second while it measures the background noise.
2. It keeps listening for the wake word **"hey jarvis"**.
3. Once woken up, say one of the commands below. A command can also be said together with the wake word, for example *"hey jarvis open youtube"*.
4. Say **"stop jarvis"** or press `Ctrl+C` to exit.

| Command | Action |
| --- | --- |
| `open google` | Opens Google in the browser |
| `open youtube` | Opens YouTube in the browser |
| `open linkedin` | Opens LinkedIn in the browser |
| `stop jarvis` | Stops Jarvis |

To add a new website, add one line to `COMMANDS` in `main.py`.

## Setup

PyAudio needs the PortAudio library, and `pyttsx3` needs eSpeak on Linux. Install them on the system first.

```bash
# Ubuntu / Debian
sudo apt install portaudio19-dev python3-dev espeak-ng

# macOS
brew install portaudio
```

Create a virtual environment and install the requirements:

```bash
cd Projects/jarvis
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python3 main.py
```

## Notes

- An internet connection is required, because speech is converted to text by Google's web API.
- Each listen waits up to 5 seconds for you to start speaking and records up to 4 seconds of speech.
- The microphone is opened only while listening, so Jarvis does not hear its own voice replies.
- On Linux, the audio driver warnings (ALSA / JACK) printed while opening the microphone are hidden.
