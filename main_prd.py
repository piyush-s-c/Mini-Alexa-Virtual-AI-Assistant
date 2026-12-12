
"""
MINI ALEXA - VIRTUAL AI ASSISTANT
Nexbridge Technologies | AI Internship Project 1

PRD-Compliant Version 1.0

Interface: Text-based terminal
Language: Python 3
Dependencies: Python Standard Library Only
Internet: Not Required
"""

import random
from datetime import datetime


# ==================================================
# USER GREETING AND NAME CAPTURE
# ==================================================

def get_user_name():

    print("\n==========================================")
    print("       MINI ALEXA - VIRTUAL ASSISTANT")
    print("==========================================")

    print("\nMini Alexa: Hello! I am Mini Alexa.")

    name = input("Mini Alexa: What is your name? ").strip()

    while not name:

        print("Mini Alexa: Please enter a valid name.")
        name = input("Your name: ").strip()

    return name.title()


def greet_user(name):

    print(f"\nMini Alexa: Nice to meet you, {name}!")

    print("Mini Alexa: Type 'help' to see what I can do.")


# ==================================================
# HELP MENU
# ==================================================

def show_help():

    print("\n")
    print("=" * 50)
    print("             MINI ALEXA HELP MENU")
    print("=" * 50)

    commands = [
        ("hello", "Greet Mini Alexa"),
        ("date", "Show current date"),
        ("time", "Show current time"),
        ("datetime", "Show date and time"),
        ("calculate", "Perform basic calculations"),
        ("quote", "Get a motivational quote"),
        ("joke", "Get a random joke"),
        ("fact", "Get an interesting fact"),
        ("game", "Play number guessing game"),
        ("recommend", "Get an activity recommendation"),
        ("perceptron", "Run perceptron demonstration"),
        ("help", "Display available commands"),
        ("exit", "Close Mini Alexa")
    ]

    for command, description in commands:

        print(f"{command:<15} - {description}")

    print("=" * 50)


# ==================================================
# COMMAND RECOGNITION
# ==================================================

def recognize_command(text):

    text = text.lower().strip()

    commands = {

        "exit": ["exit", "quit", "bye", "goodbye"],

        "help": ["help", "commands"],

        "hello": ["hello", "hi", "hey"],

        "date": ["date", "today"],

        "time": ["time", "clock"],

        "datetime": ["datetime", "date and time"],

        "calculate": ["calculate", "calculator", "calc", "math"],

        "quote": ["quote", "motivation", "inspire"],

        "joke": ["joke", "funny", "laugh"],

        "fact": ["fact", "interesting"],

        "game": ["game", "guess"],

        "recommend": ["recommend", "suggest"],

        "perceptron": ["perceptron", "neuron"]

    }

    for command, keywords in commands.items():

        for keyword in keywords:

            if text == keyword or keyword in text.split():

                return command

    return "unknown"


# ==================================================
# DATE AND TIME
# ==================================================

def show_date():

    today = datetime.now().strftime("%d %B %Y")

    print(f"\nMini Alexa: Today's date is {today}.")


def show_time():

    current_time = datetime.now().strftime("%I:%M %p")

    print(f"\nMini Alexa: The current time is {current_time}.")


def show_datetime():

    current = datetime.now().strftime(
        "%d %B %Y at %I:%M %p"
    )

    print(f"\nMini Alexa: The current date and time is {current}.")


# ==================================================
# CALCULATOR
# ==================================================

def get_number(prompt):

    while True:

        user_input = input(prompt).strip()

        try:

            number = float(user_input)

            if number.is_integer():

                return int(number)

            return number

        except ValueError:

            print("Mini Alexa: Invalid number. Please try again.")


def calculate():

    print("\nMini Alexa: Welcome to the calculator.")

    num1 = get_number("Enter the first number: ")

    operator = input(
        "Enter operator (+, -, *, /): "
    ).strip()

    if operator not in ["+", "-", "*", "/"]:

        print("Mini Alexa: Invalid operator.")

        return

    num2 = get_number("Enter the second number: ")

    if operator == "+":

        result = num1 + num2

    elif operator == "-":

        result = num1 - num2

    elif operator == "*":

        result = num1 * num2

    else:

        if num2 == 0:

            print(
                "Mini Alexa: Division by zero is not allowed."
            )

            return

        result = num1 / num2

    print(f"\nMini Alexa: The result is {result}.")


# ==================================================
# MOTIVATIONAL QUOTES
# ==================================================

QUOTES = [

    "Believe in yourself and keep moving forward.",

    "Small steps every day lead to big results.",

    "Never stop learning and improving.",

    "Your effort today builds your future.",

    "Every expert was once a beginner."

]


def tell_quote():

    quote = random.choice(QUOTES)

    print("\nMini Alexa:", quote)


# ==================================================
# JOKE GENERATOR
# ==================================================

JOKES = [

    "Why do programmers prefer dark mode? Because light attracts bugs!",

    "Why was the computer cold? It left its Windows open!",

    "Why did the programmer quit? Because they did not get arrays!",

    "What do computers eat? Microchips!",

    "Why was the keyboard tired? It had too many shifts!"

]


def tell_joke():

    joke = random.choice(JOKES)

    print("\nMini Alexa:", joke)


# ==================================================
# INTERESTING FACTS
# ==================================================

FACTS = [

    "Python was named after Monty Python's comedy group.",

    "A computer uses binary digits zero and one.",

    "Charles Babbage designed an early mechanical computer.",

    "The word algorithm comes from the name of mathematician Al Khwarizmi.",

    "Python was first released in 1991."

]


def tell_fact():

    fact = random.choice(FACTS)

    print("\nMini Alexa:", fact)


# ==================================================
# NUMBER GUESSING GAME
# ==================================================

def play_game(name):

    secret_number = random.randint(1, 100)

    attempts = 0
    max_attempts = 7

    print("\nMini Alexa: Welcome to the number guessing game!")

    print("I am thinking of a number between 1 and 100.")

    print(f"You have {max_attempts} attempts.")

    while attempts < max_attempts:

        try:

            guess = int(
                input(f"\nAttempt {attempts + 1}: Enter your guess: ")
            )

        except ValueError:

            print("Mini Alexa: Please enter a valid whole number.")

            continue

        if not 1 <= guess <= 100:

            print("Mini Alexa: Enter a number between 1 and 100.")

            continue

        attempts += 1

        if guess == secret_number:

            print(
                f"\nMini Alexa: Congratulations {name}! "
                "You guessed correctly!"
            )

            print(f"You won in {attempts} attempts.")

            return

        elif guess < secret_number:

            print("Mini Alexa: Too low! Try a higher number.")

        else:

            print("Mini Alexa: Too high! Try a lower number.")

    print("\nMini Alexa: Game over!")

    print(f"The correct number was {secret_number}.")


# ==================================================
# RULE-BASED ACTIVITY RECOMMENDATION
# ==================================================

def recommend_activity():

    hour = datetime.now().hour

    # Rule-based decision making using if-elif-else.

    if 5 <= hour < 12:

        recommendation = "Good morning! Start your day with revision."

    elif 12 <= hour < 17:

        recommendation = "Good afternoon! Focus on your main tasks."

    elif 17 <= hour < 21:

        recommendation = "Good evening! Practise coding or solve problems."

    else:

        recommendation = "It is late. Rest well and plan tomorrow's tasks."

    print("\nMini Alexa:", recommendation)


# ==================================================
# SIMPLIFIED PERCEPTRON DEMONSTRATION
# ==================================================

def perceptron_demo():

    print("\nMini Alexa: Welcome to the perceptron demonstration.")

    print("A perceptron is a simplified artificial neuron.")

    try:

        x1 = float(input("\nEnter first input (0 or 1): "))

        x2 = float(input("Enter second input (0 or 1): "))

        if x1 not in (0, 1) or x2 not in (0, 1):

            print("Mini Alexa: Inputs must be either 0 or 1.")

            return

        w1 = float(input("Enter first weight: "))

        w2 = float(input("Enter second weight: "))

        bias = float(input("Enter bias: "))

    except ValueError:

        print("Mini Alexa: Please enter valid numeric values.")

        return

    # Calculate weighted sum.

    weighted_sum = (x1 * w1) + (x2 * w2) + bias

    # Step activation function.

    output = 1 if weighted_sum >= 0 else 0

    print("\n---------- PERCEPTRON RESULT ----------")

    print(f"Input 1: {x1}")

    print(f"Input 2: {x2}")

    print(f"Weight 1: {w1}")

    print(f"Weight 2: {w2}")

    print(f"Bias: {bias}")

    print(f"Weighted Sum: {weighted_sum}")

    print(f"Final Output: {output}")

    print("---------------------------------------")

    print("Mini Alexa: Perceptron demonstration completed.")


# ==================================================
# MAIN APPLICATION
# ==================================================

def main():

    name = get_user_name()

    greet_user(name)

    show_help()

    while True:

        user_input = input(
            "\n" + name + ": "
        ).strip()

        if not user_input:

            print("Mini Alexa: Please enter a command.")

            continue

        command = recognize_command(user_input)

        if command == "exit":

            print(
                f"\nMini Alexa: Goodbye {name}! Have a great day."
            )

            break

        elif command == "help":

            show_help()

        elif command == "hello":

            print(f"\nMini Alexa: Hello {name}! How can I help you?")

        elif command == "date":

            show_date()

        elif command == "time":

            show_time()

        elif command == "datetime":

            show_datetime()

        elif command == "calculate":

            calculate()

        elif command == "quote":

            tell_quote()

        elif command == "joke":

            tell_joke()

        elif command == "fact":

            tell_fact()

        elif command == "game":

            play_game(name)

        elif command == "recommend":

            recommend_activity()

        elif command == "perceptron":

            perceptron_demo()

        else:

            print(
                "\nMini Alexa: Sorry, I did not understand that command."
            )

            print(
                "Type 'help' to see the available commands."
            )


# ==================================================
# PROGRAM START
# ==================================================

if __name__ == "__main__":

    try:

        main()

    except KeyboardInterrupt:

        print("\n\nMini Alexa: Program interrupted. Goodbye!")

    except Exception as error:

        print("\nMini Alexa: An unexpected error occurred.")

        print("Error details:", error)
