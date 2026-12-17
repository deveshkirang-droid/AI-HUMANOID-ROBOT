
from openai import OpenAI

class AIBrain:

    def __init__(self):
        self.client = OpenAI()

    def think(self, question):

        try:
            response = self.client.responses.create(
                model="gpt-6.2-sol",
                instructions=(
                    "You are ROBO, a friendly AI humanoid robot. "
                    "Answer clearly and naturally. "
                    "Keep spoken answers concise."
                ),
                input=question
            )

            return response.output_text

        except Exception as error:
            print("AI connection error:", error)
            return "Sorry, I am having trouble connecting."


if __name__ == "__main__":
    brain = AIBrain()

    while True:
        question = input("You: ")

        if question.lower() == "exit":
            break

        print("ROBO:", brain.think(question))
