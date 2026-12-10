# Jarvis - Voice Assistant

A small voice assistant that listens through the microphone, opens websites on voice commands and replies with voice.

## Files

| File | Description |
| --- | --- |
| `listen.py` | Records a short phrase from the microphone and converts it to text using Google's free speech recognition API. |
| `speak.py` | Speaks text out loud with a natural voice, using Piper (offline) or gTTS (online). |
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

## Voice

The voice is set with `VOICE_ENGINE` and `VOICE` at the top of `main.py`.

| Engine | Works offline | `VOICE` examples |
| --- | --- | --- |
| `piper` (default) | Yes | `en_US-amy-medium` (female), `en_GB-jenny_dioco-medium` (female), `en_US-lessac-medium` |
| `gtts` | No, needs internet | `en-us`, `en-uk`, `en-in`, `en-au`, `hi` |

Piper voice models (~60 MB each) are downloaded into `voices/` the first time they are used. All voices are listed at [rhasspy/piper-voices](https://huggingface.co/rhasspy/piper-voices).

`speak.py` can also be used directly:

```python
import speak

speak.Speak("Hello")                                  # Piper, default voice
speak.Speak("Hello", voice="en_GB-jenny_dioco-medium")
speak.Speak("Hello", engine="gtts", voice="en-in")
```

## Setup

PyAudio needs the PortAudio library. Install it on the system first.

```bash
# Ubuntu / Debian
sudo apt install portaudio19-dev python3-dev

# macOS
brew install portaudio
```

Create a virtual environment and install the requirements:

```bash
cd projects/jarvis_voice_assistant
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
- Replies are played with `pw-play` / `paplay` on Linux (falls back to `mpg123`, `ffplay`, `vlc` or `aplay`) and `afplay` on macOS.
- Each listen waits up to 5 seconds for you to start speaking and records up to 4 seconds of speech.
- The microphone is opened only while listening, so Jarvis does not hear its own voice replies.
- On Linux, the audio driver warnings (ALSA / JACK) printed while opening the microphone are hidden.
