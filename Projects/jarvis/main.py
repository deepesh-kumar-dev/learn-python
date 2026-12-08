import listen
# import requests
import webbrowser

def StartJarvis():
    while True:
        print('say "hey jarvis" to start conversation')
        heared_text = listen.Listening()
        if heared_text != None:
            if 'hey jarvis' in heared_text.lower():
                while True:
                    heared_text = listen.Listening()
                    print("Jarvis Listening...")
                    print('say "stop jarvis" to stop conversation')
                    if heared_text != None:
                        if 'stop jarvis' in heared_text.lower():
                            return
                        if 'open google' in heared_text.lower():
                            webbrowser.open("https://www.youtube.com/")
                        elif 'open youtube' in heared_text.lower():
                            webbrowser.open("https://www.youtube.com/")
                        elif 'open linkedin' in heared_text.lower():
                            webbrowser.open("https://www.linkedin.com/")

if __name__ == "__main__":
    print("Jarvis started")
    StartJarvis()
    print("Jarvis stopped")