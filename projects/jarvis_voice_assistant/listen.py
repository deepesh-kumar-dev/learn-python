"""
Microphone listener for the Jarvis voice assistant.

Records a short phrase from the default microphone and converts it to
text using Google's free web speech recognition API.
"""

import ctypes
import ctypes.util
import os
import sys
from contextlib import ExitStack, contextmanager

import speech_recognition as sr


def _silence_alsa_errors():
    """
    Hide ALSA warnings such as "Unknown PCM cards.pcm.rear".

    ALSA prints a warning for every audio device in its config that the
    sound card does not have. Registering an empty error handler hides
    them. Does nothing on systems without ALSA (Windows, macOS).
    """
    library = ctypes.util.find_library("asound")
    if library is None:
        return None
    try:
        asound = ctypes.cdll.LoadLibrary(library)
    except OSError:
        return None
    handler_type = ctypes.CFUNCTYPE(
        None, ctypes.c_char_p, ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_char_p
    )
    handler = handler_type(lambda *args: None)
    asound.snd_lib_error_set_handler(handler)
    # The handler must stay referenced, or Python would free it while
    # ALSA still uses it.
    return handler


_alsa_error_handler = _silence_alsa_errors()


@contextmanager
def _hide_native_stderr():
    """
    Temporarily send C library output on stderr to /dev/null.

    PortAudio prints JACK messages such as "jack server is not running"
    directly from C code, so Python cannot catch them. Python exceptions
    are not affected, they are raised as usual.
    """
    try:
        stderr_fd = sys.stderr.fileno()
    except (AttributeError, ValueError, OSError):
        # stderr is not a real file (for example inside some IDEs).
        yield
        return
    sys.stderr.flush()
    saved_fd = os.dup(stderr_fd)
    devnull_fd = os.open(os.devnull, os.O_WRONLY)
    try:
        os.dup2(devnull_fd, stderr_fd)
        yield
    finally:
        os.dup2(saved_fd, stderr_fd)
        os.close(saved_fd)
        os.close(devnull_fd)


@contextmanager
def _open_microphone():
    """Open the default microphone without the audio driver noise."""
    stack = ExitStack()
    with _hide_native_stderr():
        source = stack.enter_context(sr.Microphone())
    try:
        yield source
    finally:
        with _hide_native_stderr():
            stack.close()


# One recognizer is shared by every call, so the background noise level
# measured by calibrate() is remembered between calls.
recognizer = sr.Recognizer()
# Keep adjusting the energy threshold while running, so the assistant
# copes with background noise that changes over time.
recognizer.dynamic_energy_threshold = True
# Seconds of silence that mark the end of a phrase.
recognizer.pause_threshold = 0.6


def calibrate(duration=1):
    """
    Measure the background noise level once before listening starts.

    Args:
        duration (float): Seconds of background noise to sample.
    """
    print("Adjusting for background noise... Please stay quiet.")
    with _open_microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=duration)


def Listening(timeout=5, phrase_time_limit=4):
    """
    Listen to the microphone and return what was said as text.

    The microphone is opened only while listening, so Jarvis does not
    hear its own voice replies.

    Args:
        timeout (float): Seconds to wait for speech to start.
        phrase_time_limit (float): Maximum seconds of speech to record.

    Returns:
        str: The recognized text in lower case.
        None: If nobody spoke, the speech could not be understood or
            the recognition service could not be reached.
    """
    with _open_microphone() as source:
        try:
            audio = recognizer.listen(
                source, timeout=timeout, phrase_time_limit=phrase_time_limit
            )
        except sr.WaitTimeoutError:
            # Nobody spoke within the timeout, try again on the next call.
            return None

    try:
        # Transcribe using Google's free web API
        return recognizer.recognize_google(audio).lower()
    except sr.UnknownValueError:
        print("Could not understand the audio.")
    except sr.RequestError:
        print("Could not request results from the speech recognition service.")
    return None


if __name__ == "__main__":
    calibrate()
    print("Say something...")
    print(f"You said: {Listening()}")
