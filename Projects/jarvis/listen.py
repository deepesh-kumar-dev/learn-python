"""
Microphone listener for the Jarvis voice assistant.

Records a short phrase from the default microphone and converts it to
text using Google's free web speech recognition API.
"""

import speech_recognition as sr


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
    with sr.Microphone() as source:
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
    with sr.Microphone() as source:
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
