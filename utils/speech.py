import pyttsx3
import speech_recognition as sr


def speak(audio):

    print(
        f"DEBUG: Speaking -> {audio}"
    )

    try:

        # Create a new voice engine
        # every time to keep speech reliable
        engine = pyttsx3.init()

        engine.setProperty(
            "rate",
            150
        )

        engine.say(
            audio
        )

        engine.runAndWait()

        engine.stop()

    except Exception as error:

        print(
            "DEBUG: Text-to-speech error -> "
            f"{error}"
        )


def take_command():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:

        print(
            "Listening..."
        )

        recognizer.pause_threshold = 1

        try:

            audio = recognizer.listen(
                source,
                timeout=10,
                phrase_time_limit=10
            )

            print(
                "Recognizing..."
            )

            query = recognizer.recognize_google(
                audio,
                language="en-IN"
            )

            return query.lower().strip()

        except sr.WaitTimeoutError:

            print(
                "DEBUG: Listening timed out."
            )

            return ""

        except sr.UnknownValueError:

            print(
                "DEBUG: Could not understand the speech."
            )

            return ""

        except sr.RequestError as error:

            print(
                "DEBUG: Speech recognition service error -> "
                f"{error}"
            )

            return ""

        except Exception as error:

            print(
                f"DEBUG: Speech error -> {error}"
            )

            return ""