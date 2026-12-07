import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import urllib.parse


def speak(text):
    print("Assistant:", text)
    # Re-initialize each time: avoids the "engine goes silent after first use" bug
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()


recognizer = sr.Recognizer()
recognizer.dynamic_energy_threshold = True
recognizer.pause_threshold = 0.8


def listen():
    try:
        with sr.Microphone() as source:
            print("\nListening... Speak now!")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)

        print("Processing your speech...")
        command = recognizer.recognize_google(audio).lower()
        print("You said:", command)
        return command

    except sr.WaitTimeoutError:
        print("No speech detected.")
    except sr.UnknownValueError:
        print("Could not understand your speech.")
    except sr.RequestError as e:
        print("Speech recognition service error:", e)
    except Exception as e:
        print("Error:", e)
    return ""


speak("Voice assistant started. How can I help you?")

while True:
    command = listen()

    if not command:
        continue

    if command in ("exit", "stop", "quit") or "goodbye" in command:
        speak("Goodbye!")
        break

    elif command.startswith("search for"):
        query = command.replace("search for", "", 1).strip()
        if query:
            speak(f"Searching Google for {query}")
            webbrowser.open(
                "https://www.google.com/search?q=" +
                urllib.parse.quote_plus(query)
            )
        else:
            speak("What would you like me to search for?")

    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com/")
        speak("Opening YouTube")

    elif "open google" in command:
        webbrowser.open("https://www.google.com/")
        speak("Opening Google")

    elif "open my website" in command:
        webbrowser.open("https://mainul-islam.com/")
        speak("Opening master's website")

    elif "time" in command:
        time_now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {time_now}")

    else:
        speak("Sorry, I don't recognize that command.")
