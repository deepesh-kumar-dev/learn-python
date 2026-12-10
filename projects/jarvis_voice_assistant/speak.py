"""
Text to speech for the Jarvis voice assistant.

Two engines are supported, chosen with the "engine" parameter:

    piper - Offline neural voice (default). Voice models are downloaded
            once into the "voices" folder the first time they are used.
            Voices: https://huggingface.co/rhasspy/piper-voices
            (for example en_US-amy-medium, en_US-lessac-medium,
            en_GB-jenny_dioco-medium)

    gtts  - Google's online voice. Needs internet. The voice is an accent
            from GTTS_ACCENTS (for example en-us, en-uk, en-in).
"""

import os
import shutil
import subprocess
import sys
import tempfile
import wave
from pathlib import Path


VOICES_DIR = Path(__file__).parent / "voices"
DEFAULT_ENGINE = "piper"
DEFAULT_VOICES = {
    "piper": "en_US-amy-medium",
    "gtts": "en-us",
}

# gTTS accent -> (language, Google domain that gives the accent).
GTTS_ACCENTS = {
    "en-us": ("en", "com"),
    "en-uk": ("en", "co.uk"),
    "en-in": ("en", "co.in"),
    "en-au": ("en", "com.au"),
    "hi": ("hi", "co.in"),
}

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
    # The first player found on the system is used. pw-play and paplay
    # play both wav and mp3 (libsndfile 1.1 or newer).
    players = [
        ["pw-play", audio_path],
        ["paplay", audio_path],
        ["mpg123", "-q", audio_path],
        ["ffplay", "-nodisp", "-autoexit", "-loglevel", "quiet", audio_path],
        ["vlc", "-I", "dummy", "--play-and-exit", "--quiet", audio_path],
        ["afplay", audio_path],  # macOS
    ]
    if audio_path.endswith(".wav"):
        players.append(["aplay", "-q", audio_path])  # wav only
    for command in players:
        if shutil.which(command[0]):
            subprocess.run(command, check=False)
            return
    print("No audio player found, install pipewire or vlc.", file=sys.stderr)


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


def _speak_gtts(text, voice):
    """Say the text using Google's online text to speech."""
    from gtts import gTTS

    language, domain = GTTS_ACCENTS.get(voice, (voice, "com"))
    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as audio_file:
        audio_path = audio_file.name
    try:
        gTTS(text=text, lang=language, tld=domain).save(audio_path)
        _play(audio_path)
    finally:
        os.remove(audio_path)


ENGINES = {
    "piper": _speak_piper,
    "gtts": _speak_gtts,
}


def Speak(speach_text, engine=DEFAULT_ENGINE, voice=None):
    """
    Say the text out loud. The text is also printed on the screen.

    Errors are printed instead of raised, so a speech problem never
    stops the assistant.

    Args:
        speach_text (str): Text to say.
        engine (str): "piper" (offline) or "gtts" (online).
        voice (str): Voice for the engine. A Piper model name such as
            "en_US-amy-medium", or a gTTS accent such as "en-in".
            None uses the engine's default from DEFAULT_VOICES.
    """
    print(f"Jarvis: {speach_text}")
    if engine not in ENGINES:
        print(f"Unknown speech engine {engine!r}, use one of {list(ENGINES)}.", file=sys.stderr)
        return
    try:
        ENGINES[engine](speach_text, voice or DEFAULT_VOICES[engine])
    except Exception as error:
        print(f"Could not speak: {error}", file=sys.stderr)


if __name__ == "__main__":
    Speak("Hello, I am Jarvis. This is my offline voice.")
    Speak("And this is my online voice.", engine="gtts")
