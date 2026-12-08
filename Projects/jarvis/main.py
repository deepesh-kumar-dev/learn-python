"""
Jarvis - a simple voice assistant.

Waits for the wake word "hey jarvis", then listens for commands and
opens the matching website in the default browser. Say "stop jarvis"
to exit.

Usage:
    python3 main.py
"""

import listen
import speak
import webbrowser

def StartJarvis():
    """
    Run the Jarvis assistant loop.

    Keeps listening until the wake word "hey jarvis" is heard. After that,
    every phrase is checked for a command:

        open google   -> opens https://www.google.com/
        open youtube  -> opens https://www.youtube.com/
        open linkedin -> opens https://www.linkedin.com/
        stop jarvis   -> stops the assistant and returns

    Returns:
        None
    """
    listen.calibrate()
    while True:
        speak.Speak('say "hey jarvis" to start conversation')
        heared_text = listen.Listening()
        if heared_text != None:
            if 'hey jarvis' in heared_text.lower():
                speak.Speak("I am listening")
                while True:
                    heared_text = listen.Listening()
                    speak.Speak('say "stop jarvis" to stop conversation')
                    if heared_text != None:
                        if 'stop jarvis' in heared_text.lower():
                            return
                        if 'open google' in heared_text.lower():
                            webbrowser.open("https://www.google.com/")
                        elif 'open youtube' in heared_text.lower():
                            webbrowser.open("https://www.youtube.com/")
                        elif 'open linkedin' in heared_text.lower():
                            webbrowser.open("https://www.linkedin.com/")

if __name__ == "__main__":
    print("Jarvis started")
    StartJarvis()
    print("Jarvis stopped")