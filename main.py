import random
import re

class SimpleChatbot:
    def __init__(self):
        self.responses = {
            "greeting": [
                "Hello! How can I help you?",
                "Hi there! What can I do for you?",
                "Hey! Nice to meet you. How are you?",
                "Greetings! What's on your mind?"
            ],
            "goodbye": [
                "Goodbye! Have a great day!",
                "See you later!",
                "Take care!",
                "Bye! Come back soon!"
            ],
            "how_are_you": [
                "I'm doing great, thanks for asking!",
                "I'm functioning perfectly, thanks!",
                "All good here! How about you?",
                "Excellent! Ready to chat!"
            ],
            "name": [
                "I'm a Simple Chatbot created in Python!",
                "You can call me ChatBot!",
                "I'm your AI assistant!"
            ],
            "help": [
                "I can chat with you, answer questions, or just have a conversation!",
                "Try asking me greetings, my name, how I am, or just chat!",
                "I'm here to chat! Try saying hi, asking how I am, or anything else!"
            ],
            "default": [
                "That's interesting! Tell me more.",
                "I see, anything else?",
                "Cool! What else would you like to know?",
                "I understand. What would you like to talk about?",
                "Interesting! Can you elaborate?"
            ]
        }
        
        self.patterns = {
            "greeting": r"\b(hello|hi|hey|greetings|good morning|good afternoon|good evening)\b",
            "goodbye": r"\b(bye|goodbye|see you|farewell|exit|quit)\b",
            "how_are_you": r"\b(how are you|how are you doing|how's it going|how do you feel)\b",
            "name": r"\b(who are you|what's your name|what is your name|introduce yourself)\b",
            "help": r"\b(help|what can you do|what are you|capabilities)\b"
        }
    
    def get_response(self, user_input):
        user_input = user_input.lower().strip()
        
        # Check patterns
        for intent, pattern in self.patterns.items():
            if re.search(pattern, user_input):
                return random.choice(self.responses[intent])
        
        # Default response if no pattern matches
        return random.choice(self.responses["default"])
    
    def start_chat(self):
        print("=" * 50)
        print("  Welcome to Simple Chatbot (No API Required)")
        print("=" * 50)
        print("Type 'bye' to exit\n")
        
        while True:
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
            
            if re.search(r"\b(bye|goodbye|exit|quit)\b", user_input.lower()):
                print("Bot:", random.choice(self.responses["goodbye"]))
                break
            
            response = self.get_response(user_input)
            print(f"Bot: {response}\n")

# Start the chatbot
if __name__ == "__main__":
    chatbot = SimpleChatbot()
    chatbot.start_chat()