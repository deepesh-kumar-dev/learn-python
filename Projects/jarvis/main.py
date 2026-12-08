"""
Jarvis - a simple voice assistant.

Waits for the wake word "hey jarvis", then listens for commands and
opens the matching website in the default browser. Say "stop jarvis"
to exit.

Usage:
    python3 main.py
"""

import webbrowser

import listen
import speak


WAKE_WORD = "hey jarvis"
STOP_WORD = "stop jarvis"

# Voice command -> (name spoken back to the user, website to open).
# To add a new command, add one line here.
COMMANDS = {
    "open google": ("Google", "https://www.google.com/"),
    "open youtube": ("YouTube", "https://www.youtube.com/"),
    "open linkedin": ("LinkedIn", "https://www.linkedin.com/"),
}


def run_command(heared_text):
    """
    Run the command found in the heard text.

    Args:
        heared_text (str): Text recognized from the microphone.

    Returns:
        bool: True if a command was found and run, otherwise False.
    """
    for command, (name, url) in COMMANDS.items():
        if command in heared_text:
            speak.Speak(f"Opening {name}")
            webbrowser.open(url)
            return True
    return False


def StartJarvis():
    """
    Run the Jarvis assistant loop.

    Keeps listening until the wake word "hey jarvis" is heard. After that,
    every phrase is checked for a command from COMMANDS:

        open google   -> opens https://www.google.com/
        open youtube  -> opens https://www.youtube.com/
        open linkedin -> opens https://www.linkedin.com/
        stop jarvis   -> stops the assistant and returns

    A command can also be said together with the wake word, for example
    "hey jarvis open youtube".

    Returns:
        None
    """
    listen.calibrate()
    speak.Speak(f"Say {WAKE_WORD} to start")
    while True:
        print(f'Waiting for "{WAKE_WORD}"...')
        heared_text = listen.Listening()
        if heared_text is None or WAKE_WORD not in heared_text:
            continue

        speak.Speak("I am listening")
        print(f'Say a command, or "{STOP_WORD}" to stop.')
        # Run a command said in the same phrase as the wake word.
        run_command(heared_text)

        while True:
            print("Jarvis listening...")
            heared_text = listen.Listening()
            if heared_text is None:
                continue
            print(f"You said: {heared_text}")
            if STOP_WORD in heared_text:
                speak.Speak("Goodbye")
                return
            if not run_command(heared_text):
                speak.Speak("Sorry, I can not do that yet")


if __name__ == "__main__":
    print("Jarvis started")
    try:
        StartJarvis()
    except KeyboardInterrupt:
        # Ctrl+C pressed, exit without a traceback.
        print()
    print("Jarvis stopped")
