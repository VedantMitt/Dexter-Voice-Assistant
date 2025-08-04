import threading
import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import os
import subprocess
import smtplib
import webbrowser
import pyautogui
import pywhatkit
import pyjokes
import requests
import operator
import time

def take_command():
    r = sr.Recognizer()

    # 👇 Replace with your mic index from step 1
    mic_index = 1

    with sr.Microphone(device_index=mic_index) as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)
        r.pause_threshold = 0.8
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"You: {query}")
        return query.lower()
    except sr.UnknownValueError:
        print("Sorry, I didn't catch that.")
        return ""
    except sr.RequestError as e:
        speak("Error reaching Google speech service.")
        return ""

    
# ------------ Setup Voice ------------
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 180)

def speak(text):
    def run():
        print(f"Dexter: {text}")
        engine = pyttsx3.init('sapi5')
        voices = engine.getProperty('voices')
        engine.setProperty('voice', voices[0].id)
        engine.setProperty('rate', 180)
        engine.say(text)
        engine.runAndWait()
    threading.Thread(target=run).start()


# ------------ Time-based Greeting ------------
def wish_me():
    hour = int(datetime.datetime.now().hour)
    if 4 <= hour < 12:
        greet = "Good Morning!"
    elif 12 <= hour < 16:
        greet = "Good Afternoon!"
    else:
        greet = "Good Evening!"
    speak(f"{greet} I am Dexter. How may I help you?")



# ------------ Open in Chrome ------------
def open_website(url):
    chrome_path = "C://Program Files//Google//Chrome//Application//chrome.exe"
    webbrowser.register('chrome', None, webbrowser.BackgroundBrowser(chrome_path))
    webbrowser.get('chrome').open_new(url)

# ------------ Send Email ------------
def send_email(to, content):
    try:
        # For security, use environment variable or ask user
        password = input("Enter your email password: ")
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login('vedantsahajayoga.com@gmail.com', password)
        server.sendmail('vedantsahajayoga@gmail.com', to, content)
        server.quit()
        speak("Email sent successfully.")
    except Exception as e:
        speak("Sorry, I couldn't send the email.")
        print(e)

# ------------ Location ------------
def my_location():
    try:
        ip = requests.get('https://api.ipify.org').text
        geo = requests.get(f'https://get.geojs.io/v1/ip/geo/{ip}.json').json()
        city, country = geo['city'], geo['country']
        speak(f"You are in {city}, {country}.")
    except:
        speak("Sorry, I couldn't find your location.")

# ------------ Calculator ------------
def evaluate_expression(expression):
    try:
        def get_operator_fn(op):
            return {
                "+": operator.add,
                "-": operator.sub,
                "x": operator.mul,
                "divide": operator.truediv,
            }[op]

        parts = expression.split()
        result = get_operator_fn(parts[1])(int(parts[0]), int(parts[2]))
        speak(f"The result is {result}")
    except:
        speak("I couldn't understand the expression.")

# ------------ Main Program ------------
if __name__ == "__main__":
    wish_me()
    

    while True:
        
        query = take_command()

        if 'time' in query:
            current_time = datetime.datetime.now().strftime("%H:%M")
            speak(f"The time is {current_time}")

        elif 'wikipedia' in query:
            speak("Searching Wikipedia...")
            try:
                query = query.replace("wikipedia", "")
                result = wikipedia.summary(query, sentences=2)
                speak(result)
            except:
                speak("Sorry, I couldn't find anything.")

        elif 'open google' in query:
            open_website("https://www.google.com")

        elif 'open youtube' in query:
            open_website("https://www.youtube.com")

        elif 'play' and 'music' in query:
            music_dir = 'C:\\Users\\vedan\\Downloads\\music'
            try:
                songs = os.listdir(music_dir)
                os.startfile(os.path.join(music_dir, songs[0]))
                speak("Playing music.")
            except:
                speak("No music files found.")

        elif 'stop' and 'music' in query:
            subprocess.call(["taskkill", "/F", "/IM", "wmplayer.exe"])

        elif 'location' in query:
            my_location()

        elif 'joke' in query:
            joke = pyjokes.get_joke()
            speak(joke)

        elif 'calculate' in query:
            speak("Please say your math expression. Example: 5 plus 3")
            calc_query = take_command()
            evaluate_expression(calc_query)

        elif 'email to' in query:
            try:
                speak("What should I say?")
                content = take_command()
                to = "vedantmittal14@gmail.com"
                send_email(to, content)
            except:
                speak("Email failed.")

        elif 'search video' in query or 'youtube video' in query:
            speak("What do you want to search on YouTube?")
            video_query = take_command()
            pywhatkit.playonyt(video_query)

        elif 'open' in query:
            speak("Opening app...")
            app = query.replace("open", "").strip()
            pyautogui.hotkey('win')
            time.sleep(1)
            pyautogui.write(app)
            time.sleep(1)
            pyautogui.press('enter')

        elif 'exit' in query or 'quit' in query or 'bye' in query:
            speak("Goodbye Sir!")
            break

        elif 're' and 'run' in query:
         speak("Rerunning, sir.")
         time.sleep(1)
         python = sys.executable  # path to python.exe
         os.execl(python, python, *sys.argv)  # restart the current script
