
# ROBO - AI BRAIN
# Version 1.0

class AIBrain:

    def __init__(self):
        self.name = "ROBO"

    def think(self, question):

        question = question.lower()

        if "hello" in question:
            return "Hello! Nice to meet you."

        elif "your name" in question:
            return "My name is ROBO."

        elif "how are you" in question:
            return "I am functioning perfectly!"

        elif "what can you do" in question:
            return "I can talk, learn and help you."

        else:
            return "I don't know that yet. I am still learning!"


if __name__ == "__main__":

    brain = AIBrain()

    print("ROBO AI Brain is online!")

    while True:
        question = input("You: ")

        if question.lower() == "exit":
            print("ROBO: Goodbye!")
            break

        answer = brain.think(question)
        print("ROBO:", answer)
