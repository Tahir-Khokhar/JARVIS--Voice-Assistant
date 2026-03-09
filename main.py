import pyttsx3 as pt
import speech_recognition as sr
import webbrowser as wb
import datetime as dt
import pyjokes as pj

def sptxt():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening....")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
        try:
            print("Recognizing....")
            data = recognizer.recognize_google(audio)
            print(data)
            return data
        except sr.UnknownValueError:
            print("Not Understanding")

def sphtx(x):
    engine = pt.init()
    voices = engine.getProperty("voices")
    engine.setProperty("voice",voices[0].id)
    rate = engine.getProperty("rate")
    engine.setProperty("rate",125)
    engine.say(x)
    engine.runAndWait()

if __name__ == '__main__':
    

    if sptxt() == "burka":
        pass
    else:
        print("Thanks")