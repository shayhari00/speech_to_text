import pyttsx3

engine = pyttsx3.init()

def speak_text(text):
    """Convert text into speech (offline)."""
    engine.say(text)
    engine.runAndWait()
