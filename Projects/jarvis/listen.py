import speech_recognition as sr


def Listening():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        # print("Adjusting for ambient noise... Please wait.")
        # recognizer.adjust_for_ambient_noise(source, duration=5)
        
        # print("Listening...")
        audio = recognizer.listen(source, timeout=4, phrase_time_limit=3)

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