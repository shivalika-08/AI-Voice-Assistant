import os
import re
import sqlite3
import webbrowser
from playsound import playsound
import eel

from engine.command import speak
from engine.config import ASSISTANT_NAME
import pywhatkit as kit


conn = sqlite3.connect('viora.db')
cursor = conn.cursor()


# sound function for playing sound
def playAssistantSound():
    music_dir = "WWW\\assets\\audio\\female voice.mp3"
    playsound(music_dir)

#click sound
@eel.expose
def playClickSound():
    music_dir = "WWW\\assets\\audio\\click sound.mp3"
    playsound(music_dir)

def openCommand(query):
    query = query.replace(ASSISTANT_NAME, "")
    query = query.replace("open", "").strip().lower()
    

    if query != "":
        try:
            cursor.execute('SELECT path FROM sys_command WHERE name=?', (query,))
            results = cursor.fetchall()

            if len(results) !=0:
                speak("Opening" + query)
                os.startfile(results[0][0])
                return
            
            cursor.execute('SELECT url FROM web_command WHERE name=?', (query,))
            results = cursor.fetchall()

            if len(results) !=0:
                speak("Opening" + query)
                webbrowser.open(results[0][0])
                return
            
            speak("Opening" + query)
            try:
                os.system(f'start {query}')
            except Exception as e:
                speak("Unable to open {query}. Error: {str(e)}")

        except Exception as e:
            speak(f"Something went wrong: {str(e)}")


def PlayYoutube(query):
    search_term =extract_yt_term(query)
    if search_term:
        speak("playing" + search_term + "on YouTube")
        kit.playonyt(search_term)
    else:
        speak("Sorry, I couldn't find what to play on YouTube.")


def extract_yt_term(command):
    pattern = r'(?:play|search)\s+(.*?)\s*(?:on|in)?\s*youtube'
    match = re.search(pattern, command, re.IGNORECASE)
    return match.group(1).strip() if match else None



#def extract_yt_term(command):
#    pattern = r'play\s+(.*?)\s+an\s+youtube'
 #   match = re.search(pattern, command, re.IGNORECASE)
 #   return match.group(1) if match else None