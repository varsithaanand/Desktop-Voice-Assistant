import pyttsx3
import speech_recognition as sr

engine = pyttsx3.init()

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        # Increase these numbers to give yourself more time to speak
        try:
            audio = r.listen(source, timeout=10, phrase_time_limit=10) 
            print("Recognizing...")
            query = r.recognize_google(audio, language='en-in')
            return query.lower()
        except Exception:
            return ""