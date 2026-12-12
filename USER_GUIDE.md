# Mini Alexa – User Guide

## 1. Introduction

Mini Alexa is a simple text-based virtual AI assistant developed using Python 3.

It runs in the command-line terminal and allows users to interact with the assistant through text commands.

The assistant works offline and does not require external Python libraries.

## 2. System Requirements

- Windows operating system.
- Python 3 installed.
- Visual Studio Code or another Python editor.
- Command-line terminal.

## 3. Project Setup

### Step 1: Open the Project

Open the Mini Alexa project folder in Visual Studio Code.

### Step 2: Open the Terminal

In Visual Studio Code:

1. Click the Terminal option.
2. Select New Terminal.
3. Make sure the terminal is inside the project folder.

### Step 3: Run the Program

Enter the following command:

```bash
python main_prd.py
```

If the command does not work, try:

```bash
py main_prd.py
```

### Step 4: Enter Your Name

When the assistant asks for your name, enter your name and press Enter.

The assistant will greet you.

## 4. Available Commands

The following commands can be used to interact with Mini Alexa.

| Command | Description |
|---|---|
| `hello` | Displays a friendly greeting. |
| `date` | Displays the current date. |
| `time` | Displays the current time. |
| `datetime` | Displays the current date and time. |
| `calculate` | Opens the calculator. |
| `quote` | Displays a motivational quote. |
| `joke` | Displays a joke. |
| `fact` | Displays a random fact. |
| `game` | Starts the number guessing game. |
| `recommend` | Provides a time-based activity recommendation. |
| `perceptron` | Starts the perceptron demonstration. |
| `help` | Displays available commands. |
| `exit` | Closes the assistant. |

Note: Use the commands supported by the application's help menu.

## 5. How to Use Different Features

### 5.1 Greeting

Enter:

```text
hello
```

The assistant responds with a friendly greeting.

### 5.2 Date and Time

Enter:

```text
date
```

To display the current time:

```text
time
```

To display both:

```text
datetime
```

### 5.3 Calculator

Enter:

```text
calculate
```

Follow the instructions displayed by the assistant.

The calculator supports:

- Addition (+)
- Subtraction (-)
- Multiplication (*)
- Division (/)

It also handles invalid numbers, unsupported operators, and division by zero.

### 5.4 Motivational Quote

Enter:

```text
quote
```

The assistant displays a motivational quote from its predefined collection.

### 5.5 Joke

Enter:

```text
joke
```

The assistant displays a joke.

### 5.6 Random Fact

Enter:

```text
fact
```

The assistant displays a predefined fact.

### 5.7 Number Guessing Game

Enter:

```text
game
```

The assistant starts a number guessing game.

Instructions:

1. The assistant selects a random number between 1 and 100.
2. Enter your guess.
3. The assistant gives a hint to guess higher or lower.
4. You get seven valid attempts.
5. Try to guess the correct number.

### 5.8 Time-Based Recommendation

Enter:

```text
recommend
```

The assistant suggests an activity according to the current time of day.

### 5.9 Perceptron Demonstration

Enter:

```text
perceptron
```

Follow the instructions and provide the required inputs, weights, and bias.

The assistant calculates the weighted sum and displays the perceptron output.

### 5.10 Help

Enter:

```text
help
```

The assistant displays the available commands and their descriptions.

### 5.11 Exit

Enter:

```text
exit
```

The assistant displays a goodbye message and closes the program.

## 6. Error Handling

Mini Alexa includes basic input validation.

Examples:

- Invalid numbers are handled by the calculator.
- Division by zero displays an error message.
- Invalid guesses are handled in the guessing game.
- Non-binary perceptron inputs are rejected.
- Unknown commands display a friendly response.

## 7. Troubleshooting

| Problem | Possible Solution |
|---|---|
| Python command not recognized | Check whether Python 3 is installed and added to PATH. |
| File not found | Open the correct project folder in the terminal. |
| Program does not start | Check the filename and run `python main_prd.py`. |
| Invalid command | Enter a command displayed in the help menu. |
| Unexpected input error | Follow the prompts and enter valid values. |

## 8. Important Notes

- The application uses a text-based interface.
- Internet access is not required.
- External Python libraries are not required.
- User information is maintained only during the current session.
- The assistant does not provide voice-based interaction.

## 9. Conclusion

Mini Alexa provides a simple way to understand virtual assistants using Python programming.

This guide explains how to install, run, and use the available features of the application.