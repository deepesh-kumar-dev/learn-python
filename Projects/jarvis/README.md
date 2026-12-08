# Jarvis - Voice Assistant

A small voice assistant that listens through the microphone and opens websites on voice commands.

## Files

| File | Description |
| --- | --- |
| `listen.py` | Records a short phrase from the microphone and converts it to text using Google's free speech recognition API. |
| `main.py` | Entry point. Waits for the wake word and runs the matching command. |

## How it works

1. Run the program. It keeps listening for the wake word **"hey jarvis"**.
2. Once woken up, say one of the commands below.
3. Say **"stop jarvis"** to exit.

| Command | Action |
| --- | --- |
| `open google` | Opens Google in the browser |
| `open youtube` | Opens YouTube in the browser |
| `open linkedin` | Opens LinkedIn in the browser |
| `stop jarvis` | Stops Jarvis |

## Setup

PyAudio needs the PortAudio library installed on the system first.

```bash
# Ubuntu / Debian
sudo apt install portaudio19-dev python3-dev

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
- Each listen waits up to 4 seconds for you to start speaking and records up to 3 seconds of speech.
