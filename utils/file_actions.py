# utils/file_actions.py
import os
from config import FOLDER_PATHS
from utils.speech import speak

def open_folder(folder_name):
    if folder_name in FOLDER_PATHS:
        os.startfile(FOLDER_PATHS[folder_name])
        speak(f"Opening {folder_name} folder")
    else:
        speak("I could not find that folder path.")