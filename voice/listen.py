
import speech_recognition as sr

class RobotEars:

    def __init__(self):
        self.recognizer = sr.Recognizer()

    def listen(self):

        with sr.Microphone() as source:
            print("ROBO: I am listening...")

            self.recognizer.adjust_for_ambient_noise(
                source, duration=0.5
            )

            try:
                audio = self.recognizer.listen(
                    source, timeout=5
                )

                text = self.recognizer.recognize_google(audio)

                print("You:", text)
                return text

            except sr.UnknownValueError:
                print("ROBO: I couldn't understand.")
                return ""

            except sr.RequestError:
                print("ROBO: Speech service unavailable.")
                return ""

            except sr.WaitTimeoutError:
                print("ROBO: I didn't hear anything.")
                return ""
