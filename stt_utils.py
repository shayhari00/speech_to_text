import speech_recognition as sr

recognizer = sr.Recognizer()

def transcribe_live():
    """Capture speech from mic and return as text."""
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
        try:
            text = recognizer.recognize_google(audio)
            return text
        except sr.UnknownValueError:
            return "❌ Could not understand audio."
        except sr.RequestError as e:
            return f"⚠️ API unavailable: {e}"

def transcribe_file(file_path):
    """Transcribe uploaded audio file into text."""
    with sr.AudioFile(file_path) as source:
        audio = recognizer.record(source)
        try:
            text = recognizer.recognize_google(audio)
            return text
        except sr.UnknownValueError:
            return "❌ Could not understand audio."
        except sr.RequestError as e:
            return f"⚠️ API unavailable: {e}"
