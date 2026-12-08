"""
Microphone listener for the Jarvis voice assistant.

Records a short phrase from the default microphone and converts it to
text using Google's free web speech recognition API.
"""

import speech_recognition as sr


def Listening():
    """
    Listen to the microphone and return what was said as text.

    Waits up to 4 seconds for speech to start and records up to
    3 seconds of speech.

    Returns:
        str: The recognized text.
        None: If nobody spoke, the speech could not be understood or
            the recognition service could not be reached.
    """
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        # print("Adjusting for ambient noise... Please wait.")
        # recognizer.adjust_for_ambient_noise(source, duration=5)
        
        # print("Listening...")
        try:
            audio = recognizer.listen(source, timeout=4, phrase_time_limit=3)
        except sr.WaitTimeoutError:
            # Nobody spoke within the timeout, try again on the next call.
            return None

    try:
        # Transcribe using Google's free web API
        text = recognizer.recognize_google(audio)
        # print(f"You said: {text}")
        return text
    except sr.UnknownValueError:
        print("Could not understand the audio.")
    except sr.RequestError:
        print("Could not request results from the speech recognition service.")


if __name__ == "__main__":
    Listening()