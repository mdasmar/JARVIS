import speech_recognition as sr
import pyttsx3
import logging
import os
import datetime
import webbrowser
import wikipedia

LOG_DIR="logs"
LOG_FILE="app.log"
os.makedirs(LOG_DIR,exist_ok=True)
path=os.path.join(LOG_DIR,LOG_FILE)

logging.basicConfig(filename=path,format="[%(asctime)s] %(name)s - %(levelname)s - %(message)s",level=logging.INFO)

eng=pyttsx3.init('sapi5')
voices=eng.getProperty("voices")
eng.setProperty("voice",voices[0].id)

def speak(sent):
    eng.say(sent)
    eng.runAndWait()

def command():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold=1
        audio=r.listen(source)

    try:
        print("Recognizing...")
        query=r.recognize_google(audio,language="en-in")
        print(f"User:{query}\n")
    except Exception as e:
        logging.info(e)
        return "Say again please"
    return query

def greet():
    hour=datetime.datetime.now().hour
    if(hour>=5 and hour<12):
        speak("Good Morning, I am Jarvis.How can i help you sir?")
    elif(hour>=12 and hour<17):
        speak("Good Afternoon, I am Jarvis.How can i help you sir?")
    else:
        speak("Good Evening, I am Jarvis.How can i help you sir?")
    

greet()

while True:
    text=command().lower()
    if "time" in text:
        t=datetime.datetime.now().strftime('%H:%M:%S')
        speak(t)
    elif "name" in text:
        speak("My name is Jarvis")
    elif "bye" in text:
        speak("Good bye sir")
        exit()
    elif "google" in text:
        speak("Opening google")
        webbrowser.open("google.com")
    elif "linkedin" in text:
        speak("Opening LinkedIn")
        webbrowser.open("linkedin.com")
    elif "youtube" in text:
        speak("Opening youtube")
        webbrowser.open("youtube.com")
    elif "github" in text:
        speak("Opening Github")
        webbrowser.open("github.com")
    elif "wikipedia" in text:
        speak("Searching Wikipedia")
        text=text.replace("wikipedia","")
        res=wikipedia.summary(text,sentences=2)
        print(res)
        speak("According to wikipedia")
        speak(res)
    else:
        speak(text)