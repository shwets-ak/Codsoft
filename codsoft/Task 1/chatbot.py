import datetime
import random

greetings = ["Hello ", "Hi there ", "Hey! Nice to meet you!"]

how_are_you_responses = [
    "I'm doing great! How about you?",
    "All good here  Hope you're having a nice day!",
    "Feeling awesome and ready to help!"
]

good_responses = [
    "That's great to hear! ",
    "Nice! Keep smiling ",
    "Awesome! Anything I can help you with?"
]

bad_responses = [
    "Oh no! I hope things get better soon.",
    "I'm here to cheer you up  Tell me how I can help.",
    "Stay strong  Better days are coming."
]

jokes = [
    "Why do programmers love dark mode? Because light attracts bugs! 🐞",
    "Why did Python go to school? To improve its class! ",
    "I told my computer I needed a break… it said no problem and froze."
]

basic_info = {
    "python":
    "Python is a simple and powerful programming language used in web development, artificial intelligence, data science, and automation.",

    "chatbot":
    "A chatbot is a computer program that simulates conversation with users. It can be rule-based or AI-based.",

    "rule":
    "A rule-based system works using predefined conditions like if-else statements and keyword matching.",

    "ai":
    "Artificial Intelligence is the ability of machines to think, learn, and make decisions similar to humans."
}


def get_time():
    return datetime.datetime.now().strftime("Current time is %H:%M:%S")

def get_date():
    return datetime.date.today().strftime("Today's date is %d-%m-%Y")

def show_help():
    return (
        "\nHere are things you can ask me:\n"
        "• Greetings (hi, hello)\n"
        "• Tell how you feel (good, bad, sad, happy)\n"
        "• Ask time or date\n"
        "• Ask for a joke\n"
        "• Ask about Python, AI, chatbot, rule-based system\n"
        "• Basic conversation\n"
        "• Type 'bye' to exit\n"
    )

def explain_topic(text):
    for key in basic_info:
        if key in text:
            return basic_info[key]
    return None

print("🤖 Smart Conversation Chatbot Started!")
name = input("Bot: What's your name? ").strip().title()
print(f"Bot: Nice to meet you, {name}! How are you today?\n")



while True:
    user = input(f"{name}: ").lower().strip()

    if user in ["hi", "hello", "hey"]:
        print("Bot:", random.choice(greetings))


    elif "how are you" in user:
        print("Bot:", random.choice(how_are_you_responses))

    
    elif any(word in user for word in ["good", "fine", "happy", "great"]):
        print("Bot:", random.choice(good_responses))

    
    elif any(word in user for word in ["sad", "bad", "not good", "tired", "upset"]):
        print("Bot:", random.choice(bad_responses))

    
    elif "time" in user:
        print("Bot:", get_time())

    elif "date" in user:
        print("Bot:", get_date())

    
    elif "joke" in user:
        print("Bot:", random.choice(jokes))

    
    elif "help" in user:
        print("Bot:", show_help())

    
    else:
        topic = explain_topic(user)
        if topic:
            print("Bot:", topic)

        
        elif user in ["bye", "exit", "quit"]:
            print(f"Bot: Goodbye {name}! Have a wonderful day ")
            break

        
        else:
            print(
                "Bot: I'm still learning \n"
                "But I can:\n"
                "- Do basic conversation\n"
                "- Tell time/date\n"
                "- Tell jokes\n"
                "- Explain Python, AI, chatbot, rule-based systems\n"
                "Type 'help' to see all options."
            )
