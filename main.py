import datetime
import webbrowser
import os
from config import APPS_AND_FILES  # Ensure your dictionary is in config.py
from utils.speech import speak, take_command
import speech_recognition as sr

def run_assistant():
    speak("System activated.")
    while True:
        query = take_command().lower()
        
        if not query:
            continue
            
        # ADD THIS LINE TO SEE WHAT IT HEARS
        print(f"DEBUG: I heard -> {query}")

        
        if 'time' in query:
            strTime = datetime.datetime.now().strftime("%I:%M %p")
            print(f"DEBUG: Speaking time -> {strTime}") # Check if this prints
            speak(f"The current time is {strTime}")
            
        elif 'date' in query:
            today = datetime.datetime.now().strftime("%B %d, %Y")
            print(f"DEBUG: Speaking date -> {today}") # Check if this prints
            speak(f"Today's date is {today}")

        # 2. Open Applications (from your dictionary)
        elif 'open' in query:
            # Look for the app name in your config list
            target = query.replace("open ", "").strip()
            if target in APPS_AND_FILES:
                os.startfile(APPS_AND_FILES[target])
                speak(f"Opening {target}")
            else:
                speak(f"I don't have the path for {target} in my settings.")

        # 3. Google Search
        elif 'search' in query:
            topic = query.replace("search for", "").replace("search", "").strip()
            
            if topic:
                search_query = topic
            else:
                speak("What should I search for?")
                import time
                time.sleep(1) 
                search_query = take_command()
            
            if search_query:
                webbrowser.open(f"https://www.google.com/search?q={search_query}")
                speak(f"Searching for {search_query}")
            else:
                speak("I didn't hear a search term.")

        # 4. Exit
        elif 'stop' in query:
            speak("Goodbye!")
            break
if __name__ == "__main__":
    run_assistant()