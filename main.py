import datetime
import webbrowser
import os
import time
import threading
import urllib.parse
import urllib.request
import json
import ast
import operator
import tkinter as tk

import wikipedia
import psutil
import pyautogui

from config import APPS_AND_FILES
from utils.speech import speak, take_command


# ============================================================
# SIMPLE GUI
# ============================================================

gui_window = None
gui_status = None
gui_log = None


def create_gui():
    global gui_window, gui_status, gui_log

    if gui_window is not None:
        try:
            gui_window.lift()
            return
        except:
            pass

    gui_window = tk.Tk()
    gui_window.title("Desktop Voice Assistant")
    gui_window.geometry("500x400")

    title = tk.Label(
        gui_window,
        text="Desktop Voice Assistant",
        font=("Arial", 20, "bold")
    )
    title.pack(pady=15)

    gui_status = tk.Label(
        gui_window,
        text="Assistant is running",
        font=("Arial", 12)
    )
    gui_status.pack(pady=5)

    gui_log = tk.Text(
        gui_window,
        height=15,
        width=55
    )
    gui_log.pack(padx=10, pady=10)

    gui_window.protocol(
        "WM_DELETE_WINDOW",
        close_gui
    )

    gui_window.mainloop()


def close_gui():
    global gui_window

    if gui_window:
        gui_window.destroy()

    gui_window = None


def update_gui(message):
    global gui_window, gui_status, gui_log

    if gui_window is None:
        return

    try:
        gui_status.config(text=message)

        gui_log.insert(
            tk.END,
            message + "\n"
        )

        gui_log.see(tk.END)

        gui_window.update()

    except:
        pass


# ============================================================
# SAFE CALCULATOR
# ============================================================

operators = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow
}


def calculate_expression(expression):

    try:
        expression = expression.lower().strip()

        # Convert spoken mathematical words to symbols
        expression = expression.replace("multiplied by", "*")
        expression = expression.replace("divided by", "/")
        expression = expression.replace("times", "*")
        expression = expression.replace("plus", "+")
        expression = expression.replace("minus", "-")
        expression = expression.replace(" x ", "*")
        expression = expression.replace("x", "*")

        # Remove unnecessary words
        expression = expression.replace("calculate", "")
        expression = expression.replace("what is", "")
        expression = expression.replace("equals", "")
        expression = expression.replace("equal to", "")

        expression = expression.strip()

        print(f"DEBUG: Calculation expression -> {expression}")

        tree = ast.parse(
            expression,
            mode="eval"
        )

        def calculate(node):

            if isinstance(node, ast.Expression):
                return calculate(node.body)

            if isinstance(node, ast.Constant):
                if isinstance(node.value, (int, float)):
                    return node.value
                raise ValueError

            if isinstance(node, ast.BinOp):

                left = calculate(node.left)
                right = calculate(node.right)

                if type(node.op) not in operators:
                    raise ValueError

                operation = operators[type(node.op)]

                return operation(left, right)

            if isinstance(node, ast.UnaryOp):

                value = calculate(node.operand)

                if isinstance(node.op, ast.USub):
                    return -value

                if isinstance(node.op, ast.UAdd):
                    return value

                raise ValueError

            raise ValueError

        return calculate(tree)

    except Exception as error:

        print(
            f"DEBUG: Calculation error -> {error}"
        )

        return None


# ============================================================
# WEATHER
# ============================================================

def get_weather(city):

    try:

        city_encoded = urllib.parse.quote(city)

        url = (
            "https://wttr.in/"
            + city_encoded
            + "?format=j1"
        )

        request = urllib.request.Request(
            url,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        with urllib.request.urlopen(
            request,
            timeout=10
        ) as response:

            data = json.loads(
                response.read().decode()
            )

        current = data["current_condition"][0]

        temperature = current["temp_C"]
        feels_like = current["FeelsLikeC"]
        description = current["weatherDesc"][0]["value"]
        humidity = current["humidity"]

        return (
            f"The weather in {city} is "
            f"{description}. "
            f"The temperature is "
            f"{temperature} degrees Celsius. "
            f"It feels like {feels_like} degrees. "
            f"Humidity is {humidity} percent."
        )

    except Exception as error:

        print(
            f"DEBUG: Weather error -> {error}"
        )

        return (
            "Sorry, I could not get the weather "
            "information right now."
        )


# ============================================================
# NOTES
# ============================================================

def save_note(note):

    try:

        with open(
            "notes.txt",
            "a",
            encoding="utf-8"
        ) as file:

            current_time = datetime.datetime.now().strftime(
                "%Y-%m-%d %I:%M %p"
            )

            file.write(
                f"[{current_time}] {note}\n"
            )

        return True

    except:
        return False


def read_notes():

    try:

        if not os.path.exists("notes.txt"):
            return "You don't have any notes yet."

        with open(
            "notes.txt",
            "r",
            encoding="utf-8"
        ) as file:

            notes = file.read().strip()

        if not notes:
            return "You don't have any notes yet."

        return notes

    except:
        return "I could not read your notes."


# ============================================================
# REMINDER
# ============================================================

def reminder_function(message, seconds):

    time.sleep(seconds)

    speak(
        f"Reminder: {message}"
    )

    update_gui(
        f"Reminder: {message}"
    )


def create_reminder(message, seconds):

    thread = threading.Thread(
        target=reminder_function,
        args=(message, seconds),
        daemon=True
    )

    thread.start()


# ============================================================
# SYSTEM INFORMATION
# ============================================================

def system_information():

    cpu = psutil.cpu_percent(
        interval=1
    )

    memory = psutil.virtual_memory()

    memory_used = memory.percent

    return (
        f"CPU usage is {cpu} percent. "
        f"Memory usage is {memory_used} percent."
    )


# ============================================================
# SCREENSHOT
# ============================================================

def take_screenshot():

    try:

        folder = "screenshots"

        if not os.path.exists(folder):
            os.makedirs(folder)

        current_time = datetime.datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        filename = (
            f"{folder}/screenshot_{current_time}.png"
        )

        image = pyautogui.screenshot()

        image.save(filename)

        return filename

    except Exception as error:

        print(
            f"DEBUG: Screenshot error -> {error}"
        )

        return None


# ============================================================
# WIKIPEDIA
# ============================================================

def wikipedia_search(topic):

    try:

        wikipedia.set_lang("en")

        result = wikipedia.summary(
            topic,
            sentences=2
        )

        return result

    except wikipedia.exceptions.DisambiguationError as error:

        try:

            option = error.options[0]

            result = wikipedia.summary(
                option,
                sentences=2
            )

            return result

        except:
            return "There are multiple results for that topic."

    except:

        return (
            "Sorry, I could not find information "
            "about that topic."
        )


# ============================================================
# YOUTUBE
# ============================================================

def youtube_search(topic):

    search_url = (
        "https://www.youtube.com/results?search_query="
        + urllib.parse.quote(topic)
    )

    webbrowser.open(search_url)

    speak(
        f"Searching YouTube for {topic}"
    )


# ============================================================
# OPEN WEBSITE
# ============================================================

def open_website(name):

    websites = {
        "google":
            "https://www.google.com",

        "youtube":
            "https://www.youtube.com",

        "github":
            "https://github.com",

        "w3schools":
            "https://www.w3schools.com",

        "w3school":
            "https://www.w3schools.com",

        "linkedin":
            "https://www.linkedin.com",

        "gmail":
            "https://mail.google.com",

        "stackoverflow":
            "https://stackoverflow.com"
    }

    if name in websites:

        webbrowser.open(
            websites[name]
        )

        speak(
            f"Opening {name}"
        )

        return True

    return False


# ============================================================
# MAIN ASSISTANT
# ============================================================

def run_assistant():

    speak("System activated.")

    update_gui(
        "Assistant started"
    )

    while True:

        query = take_command()

        if not query:
            continue

        print(
            f"DEBUG: I heard -> {query}"
        )

        update_gui(
            f"You: {query}"
        )

        # ----------------------------------------------------
        # GREETING
        # ----------------------------------------------------

        if (
            "hello" in query
            or "hi" in query
            or "hey" in query
        ):

            speak(
                "Hello! How can I help you?"
            )

        # ----------------------------------------------------
        # TIME
        # ----------------------------------------------------

        elif "time" in query:

            current_time = datetime.datetime.now().strftime(
                "%I:%M %p"
            )

            speak(
                f"The current time is {current_time}"
            )

        # ----------------------------------------------------
        # DATE
        # ----------------------------------------------------

        elif "date" in query:

            today = datetime.datetime.now().strftime(
                "%B %d, %Y"
            )

            speak(
                f"Today's date is {today}"
            )

        # ----------------------------------------------------
        # WEATHER
        # ----------------------------------------------------

        elif "weather" in query:

            city = query.replace(
                "weather",
                ""
            ).replace(
                "in",
                ""
            ).replace(
                "of",
                ""
            ).strip()

            if not city:

                speak(
                    "Which city's weather would you like to know?"
                )

                city = take_command()

            if city:

                speak(
                    f"Getting weather information for {city}"
                )

                weather = get_weather(city)

                print(weather)

                speak(weather)

        # ----------------------------------------------------
        # YOUTUBE
        # ----------------------------------------------------

        elif (
            "youtube" in query
            or "play" in query
        ):

            topic = query.replace(
                "youtube",
                ""
            ).replace(
                "play",
                ""
            ).strip()

            if topic:

                youtube_search(topic)

            else:

                speak(
                    "What should I search for on YouTube?"
                )

                topic = take_command()

                if topic:
                    youtube_search(topic)

        # ----------------------------------------------------
        # WIKIPEDIA
        # ----------------------------------------------------

        elif (
            "wikipedia" in query
            or "who is" in query
            or "what is" in query
        ):

            topic = query.replace(
                "wikipedia",
                ""
            ).replace(
                "who is",
                ""
            ).replace(
                "what is",
                ""
            ).strip()

            if topic:

                speak(
                    f"Searching Wikipedia for {topic}"
                )

                result = wikipedia_search(
                    topic
                )

                print(result)

                speak(result)

            else:

                speak(
                    "What would you like me to search for?"
                )

        # ----------------------------------------------------
        # CALCULATOR
        # ----------------------------------------------------

        elif (
            "calculate" in query
            or "calculator" in query
            ):

            expression = query.replace(
                "calculate",
                ""
            ).replace(
                "calculator",
                ""
            ).strip()

            result = calculate_expression(
                expression
            )

            if result is not None:

                speak(
                    f"The answer is {result}"
                )

            else:

                speak(
                    "Sorry, I could not calculate that."
                )

        # ----------------------------------------------------
        # TAKE NOTE
        # ----------------------------------------------------

        elif (
            "take a note" in query
            or "make a note" in query
            or "write a note" in query
        ):

            speak(
                "What should I write down?"
            )

            note = take_command()

            if note:

                if save_note(note):

                    speak(
                        "Your note has been saved."
                    )

                else:

                    speak(
                        "I could not save your note."
                    )

        # ----------------------------------------------------
        # READ NOTES
        # ----------------------------------------------------

        elif (
            "read my notes" in query
            or "show my notes" in query
        ):

            notes = read_notes()

            print(notes)

            speak(notes)

        # ----------------------------------------------------
        # REMINDER
        # ----------------------------------------------------

                # ----------------------------------------------------
        # REMINDER
        # ----------------------------------------------------

        elif (
            "remind me" in query
            or "set a reminder" in query
            or "set reminder" in query
            or "reminder" in query
        ):

            speak(
                "What should I remind you about?"
            )

            message = take_command()

            if not message:
                speak(
                    "I did not hear what you want me to remember."
                )
                continue

            speak(
                "How many minutes from now?"
            )

            minutes_text = take_command()

            if not minutes_text:
                speak(
                    "I did not hear the number of minutes."
                )
                continue

            minutes_text = minutes_text.lower().strip()

            print(
                f"DEBUG: Reminder time -> {minutes_text}"
            )

            # Spoken numbers
            number_words = {
                "zero": 0,
                "one": 1,
                "two": 2,
                "three": 3,
                "four": 4,
                "five": 5,
                "six": 6,
                "seven": 7,
                "eight": 8,
                "nine": 9,
                "ten": 10,
                "eleven": 11,
                "twelve": 12,
                "fifteen": 15,
                "twenty": 20,
                "thirty": 30,
                "forty": 40,
                "fifty": 50,
                "sixty": 60
            }

            # Remove minute/minutes
            cleaned_time = minutes_text.replace(
                "minutes", ""
            ).replace(
                "minute", ""
            ).strip()

            try:

                if cleaned_time in number_words:

                    minutes = number_words[
                        cleaned_time
                    ]

                else:

                    minutes = float(
                        cleaned_time
                    )

                if minutes <= 0:

                    speak(
                        "Please give me a number greater than zero."
                    )
                    continue

                seconds = int(
                    minutes * 60
                )

                create_reminder(
                    message,
                    seconds
                )

                if minutes == 1:

                    speak(
                        "Okay. I will remind you in one minute."
                    )

                else:

                    speak(
                        f"Okay. I will remind you in {minutes} minutes."
                    )

            except Exception as error:

                print(
                    f"DEBUG: Reminder error -> {error}"
                )

                speak(
                    "Sorry, I could not understand the reminder time."
                )

        # ----------------------------------------------------
        # SYSTEM INFORMATION
        # ----------------------------------------------------

        elif (
            "system information" in query
            or "computer information" in query
            or "system status" in query
        ):

            information = system_information()

            print(information)

            speak(information)

        # ----------------------------------------------------
        # SCREENSHOT
        # ----------------------------------------------------

        elif (
            "screenshot" in query
            or "screen shot" in query
        ):

            filename = take_screenshot()

            if filename:

                speak(
                    "Screenshot taken successfully."
                )

                print(
                    f"Screenshot saved at {filename}"
                )

            else:

                speak(
                    "Sorry, I could not take the screenshot."
                )

        # ----------------------------------------------------
        # OPEN APPLICATION / WEBSITE
        # ----------------------------------------------------

        elif "open" in query:

            target = query.replace(
                "open",
                "",
                1
            ).strip()

            print(
                f"DEBUG: Opening target -> {target}"
            )

            # Website
            if open_website(target):
                continue

            # Configured application
            if target in APPS_AND_FILES:

                path = APPS_AND_FILES[target]

                if path.startswith("http"):

                    webbrowser.open(path)

                else:

                    try:

                        os.startfile(path)

                    except Exception as error:

                        print(
                            "DEBUG: Could not open application -> "
                            f"{error}"
                        )

                        speak(
                            f"I could not open {target}"
                        )

                        continue

                speak(
                    f"Opening {target}"
                )

            else:

                speak(
                    f"I don't have {target} in my settings."
                )

        # ----------------------------------------------------
        # GOOGLE SEARCH
        # ----------------------------------------------------

        elif "search" in query:

            topic = query.replace(
                "search for",
                "",
                1
            )

            topic = topic.replace(
                "search",
                "",
                1
            ).strip()

            if topic:

                search_query = topic

            else:

                speak(
                    "What should I search for?"
                )

                time.sleep(1)

                search_query = take_command()

            if search_query:

                search_query = search_query.strip()

                print(
                    f"DEBUG: Searching for -> {search_query}"
                )

                search_url = (
                    "https://www.google.com/search?q="
                    + urllib.parse.quote(
                        search_query
                    )
                )

                webbrowser.open(
                    search_url
                )

                speak(
                    f"Searching for {search_query}"
                )

            else:

                speak(
                    "I didn't hear a search term."
                )

        # ----------------------------------------------------
        # STOP
        # ----------------------------------------------------

        elif (
            "stop" in query
            or "exit" in query
            or "quit" in query
            or "goodbye" in query
        ):

            speak(
                "Goodbye!"
            )

            update_gui(
                "Assistant stopped"
            )

            break

        # ----------------------------------------------------
        # UNKNOWN COMMAND
        # ----------------------------------------------------

        else:

            speak(
                "Sorry, I don't understand that command."
            )


# ============================================================
# PROGRAM START
# ============================================================

if __name__ == "__main__":

    # Start GUI in another thread
    gui_thread = threading.Thread(
        target=create_gui,
        daemon=True
    )

    gui_thread.start()

    time.sleep(1)

    run_assistant()