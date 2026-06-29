import re
import random
from datetime import datetime


class RuleBasedChatbot:
    def __init__(self):
        self.bot_name = "NovaBot"

        self.rules = [
            (r"\b(hi|hello|hey|hii|good morning|good evening)\b", self.greet),
            (r"\bhow are you\b", self.how_are_you),
            (r"\bwhat is your name\b|\byour name\b", self.bot_name_response),
            (r"\bwho created you\b|\bwho made you\b", self.creator),
            (r"\btime\b", self.current_time),
            (r"\bdate\b", self.current_date),
            (r"\bpython\b", self.python_info),
            (r"\b(ai|artificial intelligence)\b", self.ai_info),
            (r"\b(machine learning|ml)\b", self.ml_info),
            (r"\bthank(s| you)?\b", self.thank_you),
            (r"\b(help|commands)\b", self.help_menu),
            (r"\b(bye|exit|quit)\b", self.goodbye)
        ]

    def greet(self):
        return random.choice([
            "Hello! Nice to meet you.",
            "Hi! How can I assist you today?",
            "Welcome! Feel free to ask me anything."
        ])

    def how_are_you(self):
        return "I'm functioning perfectly and ready to help."

    def bot_name_response(self):
        return f"My name is {self.bot_name}. I'm a Rule-Based Chatbot."

    def creator(self):
        return "I was developed in Python using predefined conversational rules."

    def current_time(self):
        return "Current Time: " + datetime.now().strftime("%I:%M:%S %p")

    def current_date(self):
        return "Today's Date: " + datetime.now().strftime("%d-%m-%Y")

    def python_info(self):
        return ("Python is a high-level programming language widely used for "
                "AI, Data Science, Web Development, Automation, and Cybersecurity.")

    def ai_info(self):
        return ("Artificial Intelligence is the field of creating systems "
                "that can perform tasks requiring human intelligence.")

    def ml_info(self):
        return ("Machine Learning is a branch of AI where computers learn "
                "patterns from data without explicit programming.")

    def thank_you(self):
        return "You're welcome! Glad I could help."

    def help_menu(self):
        return (
            "\nAvailable Commands:\n"
            "- hello\n"
            "- how are you\n"
            "- your name\n"
            "- who created you\n"
            "- time\n"
            "- date\n"
            "- python\n"
            "- ai\n"
            "- machine learning\n"
            "- thanks\n"
            "- bye\n"
        )

    def goodbye(self):
        return "Goodbye! Have a wonderful day."

    def get_response(self, user_input):
        user_input = user_input.lower().strip()

        for pattern, action in self.rules:
            if re.search(pattern, user_input):
                return action()

        return random.choice([
            "Sorry, I didn't understand that.",
            "Could you please rephrase your question?",
            "I'm still learning. Try asking something else."
        ])


def main():
    chatbot = RuleBasedChatbot()

    print("=" * 60)
    print("        PROFESSIONAL RULE-BASED CHATBOT")
    print("=" * 60)
    print("Type 'help' to view available commands.")
    print("Type 'bye' to exit.\n")

    while True:
        user = input("You : ")

        response = chatbot.get_response(user)

        print(f"{chatbot.bot_name} :", response)

        if user.lower().strip() in ["bye", "exit", "quit"]:
            break


if __name__ == "__main__":
    main()