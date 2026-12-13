# 🎙️ Desktop Voice Assistant

A Python-based **Desktop Voice Assistant** that allows users to interact with their Windows computer using voice commands. The assistant can perform everyday tasks such as opening applications and websites, checking the weather, searching Wikipedia, performing calculations, creating reminders, taking screenshots, saving notes, and monitoring system information.

## 🚀 Features

- 🎤 Voice command recognition
- 🔊 Text-to-speech responses
- 🌐 Open websites such as Google, YouTube, GitHub, LinkedIn and Gmail
- 💻 Open Windows applications such as Notepad and Chrome
- 🔎 Google and YouTube search
- 📚 Wikipedia information search
- 🌦️ Weather information
- 🧮 Voice-based calculations
- ⏰ Voice-based reminders
- 📝 Save personal notes
- 📸 Take screenshots
- 💻 Check system information
- 🕐 Get current time and date
- ❌ Exit using voice commands
- 🖥️ Windows `.exe` application using PyInstaller

## 🌐 Project Links

- **📂 Source Code:** https://github.com/varsithaanand/Desktop-Voice-Assistant
- **⬇️ Download Windows Application:** https://github.com/varsithaanand/Desktop-Voice-Assistant/releases
- **🚀 Deployment:** Available as a downloadable Windows `.exe` through GitHub Releases

> **Note:** This is a Windows desktop application, so it is distributed as an executable rather than hosted as a web application.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Tkinter | Graphical user interface |
| SpeechRecognition | Voice command recognition |
| PyAudio | Microphone input |
| pyttsx3 | Text-to-speech |
| Wikipedia | Information search |
| psutil | System information |
| PyAutoGUI | Screenshot functionality |
| urllib | Weather API requests |
| PyInstaller | Windows executable creation |

## 📂 Project Structure

```text
Desktop-Voice-Assistant/
│
├── main.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── utils/
    ├── __init__.py
    └── speech.py
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/varsithaanand/Desktop-Voice-Assistant.git
```

### 2. Open the project

```bash
cd Desktop-Voice-Assistant
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python main.py
```

Make sure your computer has a working **microphone and speaker**.

## 🎤 Example Voice Commands

You can try commands such as:

```text
"What time is it?"

"What is today's date?"

"Open YouTube"

"Open GitHub"

"Search Python on Google"

"Search Java tutorials on YouTube"

"What is Python?"

"Calculate 10 plus 20"

"What's the weather?"

"Remind me"

"Take a screenshot"

"Save a note"

"Show system information"

"Exit"
```

## 📦 Windows Executable

The project can be packaged as a standalone Windows application using **PyInstaller**.

Build the executable with:

```bash
pyinstaller --onefile --windowed --name DesktopAssistant main.py
```

The generated application will be available at:

```text
dist/DesktopAssistant.exe
```

The compiled `.exe` is published through the **GitHub Releases** section.

## 🔐 Safety

The calculator uses a restricted expression parser instead of directly executing arbitrary Python code. This helps prevent unsafe code execution through calculator commands.

## 📌 Future Improvements

- Add a customizable wake word
- Improve natural-language command recognition
- Add more desktop application controls
- Add a modern graphical interface
- Add multilingual voice support
- Add configurable user preferences
- Improve reminder scheduling
- Add more system automation features

## 👩‍💻 Author

**Varsitha Anandakumar**

B.Sc. Computer Technology  
KG College of Arts and Science

### Skills Demonstrated

- Python
- Object-oriented programming
- GUI development
- API integration
- Voice recognition
- Text-to-speech
- File handling
- System automation
- Exception handling
- Git and GitHub
- Application packaging with PyInstaller

## ⭐ Project Highlights

This project demonstrates how Python can be used to combine **voice recognition, text-to-speech, APIs, GUI development, and Windows automation** into a single desktop application.
