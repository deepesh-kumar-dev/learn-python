"""
Text to speech for the Jarvis voice assistant.

Uses Piper, an offline neural text to speech engine, for a natural
sounding voice. Voice models are downloaded once into the "voices"
folder the first time they are used.

Voice models: https://huggingface.co/rhasspy/piper-voices
(for example en_US-amy-medium, en_US-lessac-medium, en_GB-jenny_dioco-medium)
"""

import os
import shutil
import subprocess
import sys
import tempfile
import wave
from pathlib import Path


VOICES_DIR = Path(__file__).parent / "voices"
DEFAULT_VOICE = "en_US-amy-medium"

# Loaded Piper voice models, so each model is loaded only once.
_piper_voices = {}


def _load_piper_voice(voice):
    """
    Load a Piper voice model, downloading it first if needed.

    Args:
        voice (str): Piper voice model name, e.g. "en_US-amy-medium".

    Returns:
        piper_tts.PiperVoice: The loaded voice.
    """
    if voice not in _piper_voices:
        from piper_tts import PiperVoice
        from piper_tts.download_voices import download_voice

        model_path = VOICES_DIR / f"{voice}.onnx"
        if not model_path.exists():
            print(f"Downloading voice model {voice}... (only the first time)")
            VOICES_DIR.mkdir(exist_ok=True)
            download_voice(voice, VOICES_DIR)
        _piper_voices[voice] = PiperVoice.load(model_path)
    return _piper_voices[voice]


def _play(audio_path):
    """
    Play an audio file and wait until it finishes.

    Args:
        audio_path (str): Path of the audio file to play.
    """
    players = [
        ["pw-play", audio_path],
        ["paplay", audio_path],
        ["aplay", "-q", audio_path],
        ["afplay", audio_path],  # macOS
    ]
    for command in players:
        if shutil.which(command[0]):
            subprocess.run(command, check=False)
            return
    print("No audio player found, install pipewire or alsa-utils.", file=sys.stderr)


def _speak_piper(text, voice):
    """Say the text using a Piper voice model."""
    piper_voice = _load_piper_voice(voice)
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as audio_file:
        audio_path = audio_file.name
    try:
        with wave.open(audio_path, "wb") as wav_file:
            piper_voice.synthesize_wav(text, wav_file)
        _play(audio_path)
    finally:
        os.remove(audio_path)


def Speak(speach_text, voice=DEFAULT_VOICE):
    """
    Say the text out loud. The text is also printed on the screen.

    Errors are printed instead of raised, so a speech problem never
    stops the assistant.

    Args:
        speach_text (str): Text to say.
        voice (str): Piper voice model name.
    """
    print(f"Jarvis: {speach_text}")
    try:
        _speak_piper(speach_text, voice)
    except Exception as error:
        print(f"Could not speak: {error}", file=sys.stderr)


if __name__ == "__main__":
    Speak("Hello, I am Jarvis. My first code on text to speech.")
