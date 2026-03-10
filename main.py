import pyttsx3
import speech_recognition as sr
import webbrowser
import datetime
import pyjokes

# Initialize speech engine
engine = pyttsx3.init()
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate", 130)
# Initialize speech engine
engine = pyttsx3.init()
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate", 130)

# Speak function
def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# Listen function
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)
        try:
            audio = r.listen(source, timeout=5)
            print("Recognizing...")
            command = r.recognize_google(audio)
            command = command.lower()
            print("You said:", command)
            return command
        except sr.WaitTimeoutError:
            print("Listening timed out")
            return ""
        except sr.UnknownValueError:
            print("Could not understand audio")
            return ""
        except sr.RequestError as e:
            print(f"Google API error: {e}")
            return ""

# Handle commands
def handle_command(command):
    if "hello" in command:
        speak("Hello! How are you?")
    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    elif "open facebook" in command:
        speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com")
    elif "time" in command:
        time = datetime.datetime.now().strftime("%I:%M %p")
        speak("The time is " + time)
    elif "date" in command:
        date = datetime.datetime.now().strftime("%B %d, %Y")
        speak("Today's date is " + date)
    elif "joke" in command:
        joke = pyjokes.get_joke()
        print("Joke:", joke)
        speak(joke)
    elif "exit" in command or "stop" in command or "quit" in command:
        speak("Goodbye! Have a great day.")
        return False
    elif command != "":
        speak("Sorry, I did not understand that command. Please try again.")
    return True

# Main program
if __name__ == "__main__":
    speak("Hello! I am your voice assistant. How can I help you?")
    running = True
    while running:
        command = listen()
        if command:
            running = handle_command(command)
