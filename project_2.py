import speech_recognition as sr
import webbrowser
import pyttsx3
import requests
from openai import OpenAI

# 🔑 Put your API keys here
OPENAI_API_KEY = "your_openai_api_key"
NEWS_API_KEY = "your_news_api_key"

# OpenAI client
client = OpenAI(api_key=OPENAI_API_KEY)

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    """Convert text to speech"""
    engine.say(text)
    engine.runAndWait()

def get_openai_response(prompt):
    """Ask OpenAI for a response"""
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=100,
            temperature=0.7
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print("OpenAI Error:", e)
        return "Sorry, I couldn't get a response from OpenAI."

def processCommand(c):
    c = c.lower()

    if "open google" in c:
        webbrowser.open("https://google.com")
    elif "open facebook" in c:
        webbrowser.open("https://facebook.com")
    elif "open linkedin" in c:
        webbrowser.open("https://linkedin.com")
    elif "open instagram" in c:
        webbrowser.open("https://instagram.com")
    elif "open youtube" in c:
        webbrowser.open("https://youtube.com")

    elif c.startswith("play"):
        # 🎵 Flexible music library
        musiclibrary = {
            "preet": "https://example.com/preet",
            "song1": "https://example.com/song1",
            "song2": "https://example.com/song2"
        }
        song = c.replace("play", "").strip()
        found = False
        for key, link in musiclibrary.items():
            if key in song:
                webbrowser.open(link)
                speak(f"Playing {key}")
                found = True
                break
        if not found:
            speak("Sorry, I don't have that song.")

    elif "news" in c:
        try:
            url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={NEWS_API_KEY}"
            r = requests.get(url)
            data = r.json()
            if data.get("status") == "ok":
                articles = data["articles"]
                speak("Here are the top headlines.")
                for i, article in enumerate(articles[:5], start=1):
                    print(f"{i}. {article['title']}")
                    speak(article["title"])
            else:
                speak("Sorry, I couldn't fetch the news.")
        except Exception as e:
            print("Error fetching news:", e)
            speak("Something went wrong while fetching the news.")

    else:
        speak("Let me think...")
        response = get_openai_response(c)
        print("OpenAI Response:", response)
        speak(response)

if __name__ == "__main__":
    speak("Hey Amit, how can I help you...")

    while True:
        try:
            with sr.Microphone() as source:
                print("Calibrating microphone for ambient noise...")
                recognizer.adjust_for_ambient_noise(source, duration=1)

                print("Listening for wake word...")
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)

            word = recognizer.recognize_google(audio).lower()
            print("Heard:", word)

            if "jarvis" in word:
                speak("Yes, I'm listening...")

                with sr.Microphone() as source:
                    recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    print("Listening for command...")
                    audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)

                command = recognizer.recognize_google(audio)
                print("You said:", command)
                processCommand(command)

        except sr.WaitTimeoutError:
            print("Listening timed out...")
        except sr.UnknownValueError:
            print("Sorry, I didn't understand that.")
        except Exception as e:
            print("Error:", e)
