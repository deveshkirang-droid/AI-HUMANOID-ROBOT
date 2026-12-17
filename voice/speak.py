
import pyttsx3

class RobotVoice:

    def __init__(self):
        self.engine = pyttsx3.init()
        self.engine.setProperty("rate", 160)
        self.engine.setProperty("volume", 1.0)

    def speak(self, message):
        print("ROBO:", message)
        self.engine.say(message)
        self.engine.runAndWait()


if __name__ == "__main__":
    robo = RobotVoice()
    robo.speak("Hello! I am ROBO. Your AI robot.")
