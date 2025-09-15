import speech_recognition as sr
import pyttsx3
import datetime

# Initialize text-to-speech engine
engine = pyttsx3.init()

def speak(text):
    """Convert text to speech."""
    engine.say(text)
    engine.runAndWait()

def recognize_speech():
    """Capture and recognize voice input."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        try:
            audio = recognizer.listen(source, timeout=5)
            command = recognizer.recognize_google(audio).lower()
            print(f"You said: {command}")
            return command
        except sr.UnknownValueError:
            print("Sorry, I couldn't understand.")
            return None
        except sr.RequestError:
            print("Speech recognition service is unavailable.")
            return None
        except sr.WaitTimeoutError:
            print("No speech detected.")
            return None

def process_command(command):
    """Process the recognized command and respond."""
    if command:
        if "your name" in command:
            speak("My name is Voice Bot.")
        elif "date" in command:
            date = datetime.datetime.now().strftime("%B %d, %Y")
            speak(f"Today's date is {date}.")
        elif "time" in command:
            time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {time}.")
        else:
            speak("Sorry, I didn't understand that.")

# Run the voice bot
if __name__ == "__main__":
    speak("Hello! How can I assist you?")
    while True:
        user_command = recognize_speech()
        if user_command:
            if "exit" in user_command or "stop" in user_command:
                speak("Goodbye!")
                break
            process_command(user_command)