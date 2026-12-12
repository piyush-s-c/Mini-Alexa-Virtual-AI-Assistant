# Mini Alexa – Virtual AI Assistant

## 1. Project Overview

Mini Alexa is a simple, rule-based Virtual AI Assistant developed using Python 3. It interacts with users through a text-based command-line interface and performs various tasks based on user commands.

The assistant can display the current date and time, perform mathematical calculations, provide motivational quotes, jokes and interesting facts, play a number guessing game, and demonstrate basic Artificial Intelligence concepts.

The project demonstrates fundamental programming and AI concepts, including rule-based systems, keyword matching, conditional decision-making, input validation, and a simplified perceptron.

The application is designed to work completely offline without external APIs or third-party libraries.

## 2. Project Objectives

- Develop a simple command-based virtual assistant using Python.
- Understand the working of rule-based systems.
- Implement command recognition using predefined keywords and conditions.
- Perform basic mathematical calculations.
- Implement input validation and error handling.
- Demonstrate a simplified artificial neuron using a perceptron.
- Develop an offline application using Python's standard library.
- Practise structured and readable Python programming.

## 3. Features

The project includes the following features:

1. **Personalized Greeting:** Greets the user and asks for their name. Uses the name during the current session.
2. **Date and Time:** Displays the current date, time, or both.
3. **Calculator:** Performs addition, subtraction, multiplication, and division.
4. **Motivational Quotes:** Displays randomly selected motivational quotes.
5. **Jokes:** Provides randomly selected jokes.
6. **Interesting Facts:** Displays interesting predefined facts.
7. **Number Guessing Game:** Allows the user to guess a randomly generated number between 1 and 100, with higher/lower hints and a maximum of seven valid attempts.
8. **Time-Based Recommendations:** Suggests activities based on the current time of day.
9. **Perceptron Demonstration:** Accepts binary inputs, weights, and bias, calculates the weighted sum, and generates a binary output.
10. **Help Menu:** Displays the available commands and their descriptions.
11. **Command Recognition:** Identifies supported commands using predefined rules and keyword matching.
12. **Graceful Exit:** Allows the user to close the assistant using supported exit commands.

## 4. Technologies Used

| Component | Technology |
|---|---|
| Programming Language | Python 3 |
| Development Environment | Visual Studio Code |
| Interface | Command-Line / Terminal |
| Random Operations | `random` module |
| Date and Time Operations | `datetime` module |
| Application Type | Rule-Based Virtual Assistant |

**Libraries:** Python standard library only.

No third-party packages, external APIs, databases, or internet connection are required.

## 5. System Requirements

### Hardware Requirements
- Desktop computer or laptop.
- Keyboard and display.
- Basic computer processing capabilities.

### Software Requirements
- Python 3.
- Visual Studio Code or any Python-compatible code editor.
- Terminal or command prompt.

An internet connection is not required to execute the application.

## 6. Project Structure

The official PRD-compliant project is organized as follows:

```text
Mini-Alexa/
│
├── main_prd.py
├── README.md
├── USER_GUIDE.md
├── REQUIREMENTS_TRACEABILITY.md
└── TESTING_REPORT.md
```

### File Descriptions

- **main_prd.py:** Main Python program containing all assistant functions, command recognition, calculator, guessing game, recommendation logic, and perceptron demonstration.
- **README.md:** Provides the project overview, objectives, features, technologies, setup instructions, and technical details.
- **USER_GUIDE.md:** Explains how to run the assistant and use its commands.
- **REQUIREMENTS_TRACEABILITY.md:** Maps the project implementation to the functional requirements in the PRD.
- **TESTING_REPORT.md:** Documents manual testing, expected results, and test status.

## 7. Installation and Execution

### Step 1: Install Python

Install Python 3 on your computer if it is not already installed.

### Step 2: Open the Project Folder

Open the Mini-Alexa project folder in Visual Studio Code.

### Step 3: Open the Terminal

Open the integrated terminal in Visual Studio Code.

### Step 4: Execute the Program

Run the following command:

```bash
python main_prd.py
```

If required on Windows, use:

```bash
py main_prd.py
```

### Step 5: Start Interacting

The assistant will greet the user and ask for their name.

Enter your name and use the `help` command to view the supported commands.

## 8. Available Commands

The assistant supports the following main commands:

| Command | Description |
|---|---|
| `hello` | Displays a personalized greeting |
| `date` | Displays the current date |
| `time` | Displays the current time |
| `datetime` | Displays the current date and time |
| `calculate` | Performs mathematical calculations |
| `quote` | Displays a motivational quote |
| `joke` | Displays a joke |
| `fact` | Displays an interesting fact |
| `game` | Starts the number guessing game |
| `recommend` | Provides a time-based recommendation |
| `perceptron` | Starts the perceptron demonstration |
| `help` | Displays the available commands |
| `exit` | Closes the assistant |

The program may also recognize selected natural-language phrases through its predefined command-matching rules.

Use the exact command names displayed by the program's help menu.

## 9. Artificial Intelligence Concepts Used

### 9.1 Rule-Based System

A rule-based system uses predefined conditions and instructions to perform specific tasks.

Mini Alexa uses conditional statements such as `if`, `elif`, and `else` to identify commands and execute the corresponding functions.

### 9.2 Keyword Matching

The assistant checks user input for supported keywords and phrases.

Based on the recognized command, it selects and executes the appropriate operation.

### 9.3 Human-Computer Interaction

The program accepts text input from the user through the terminal and displays responses using text output.

This provides a simple way for users to interact with the application.

### 9.4 Session-Based Name Handling

The assistant stores the user's name in a variable during program execution.

It can reuse the name in later responses, but the information is not permanently stored.

### 9.5 Simplified Perceptron Demonstration

A perceptron is a basic computational model inspired by an artificial neuron.

The project demonstrates how inputs, weights, and bias can be used to calculate a binary output.

**Weighted Sum Formula:**

Weighted Sum = (Input 1 × Weight 1) + (Input 2 × Weight 2) + Bias

**Activation Rule:**

- If the weighted sum is greater than or equal to zero, the output is `1`.
- If the weighted sum is less than zero, the output is `0`.

This feature is an educational demonstration of a perceptron and does not involve model training.

## 10. Error Handling and Input Validation

The assistant includes basic error handling to improve reliability.

It handles situations such as:

- Invalid numeric input in the calculator.
- Division by zero.
- Invalid guesses in the number guessing game.
- Guesses outside the permitted range of 1 to 100.
- Invalid binary inputs in the perceptron demonstration.
- Unsupported or unknown commands.
- User interruption or terminal input closure where handled by the program.

These checks help the assistant respond appropriately instead of terminating unexpectedly during supported interactions.

## 11. Testing

Manual testing is used to verify the functionality of the application.

The testing process includes:

- Checking the personalized greeting.
- Verifying date and time functionality.
- Testing addition, subtraction, multiplication, and division.
- Checking invalid calculator inputs and division by zero.
- Testing motivational quotes, jokes, and facts.
- Verifying the number guessing game's hints and attempt limit.
- Checking the help menu.
- Testing time-based recommendations.
- Verifying the perceptron output.
- Testing unknown-command handling.
- Checking graceful program termination.

Detailed test cases, expected results, and recorded statuses are maintained in `TESTING_REPORT.md`.

## 12. Project Scope and PRD Compliance

The official implementation is designed according to the Nexbridge Technologies project requirements.

The application follows these important restrictions:

- Text-only command-line interface.
- Python standard-library-only execution.
- No external libraries or third-party packages.
- No internet or network calls.
- No microphone or speech-recognition functionality.
- No text-to-speech functionality.
- No permanent storage of user information.

The project focuses on a simple offline, rule-based virtual assistant.

## 13. Limitations

- The assistant recognizes predefined commands and selected phrases rather than understanding unrestricted natural language.
- Motivational quotes, jokes, and facts are selected from predefined lists.
- Recommendations are based on fixed time-based conditions.
- The user's name is retained only during the current session.
- The perceptron is a simplified educational demonstration and is not a trained machine-learning model.
- The calculator supports basic arithmetic operations.

## 14. Future Enhancements

The following features may be explored in separate enhanced versions of the project, subject to the applicable project requirements:

- Voice recognition and speech output.
- Improved natural-language processing.
- Additional commands and interactive features.
- Graphical user interface.
- Integration of trained machine-learning models.
- Optional persistent storage.

These enhancements are not part of the original PRD-compliant implementation.

## 15. Conclusion

Mini Alexa demonstrates how Python can be used to develop a simple, interactive, and offline virtual assistant.

The project combines rule-based command processing, basic automation, mathematical calculations, random information generation, input validation, and a simplified perceptron demonstration.

It provides practical experience in Python programming while introducing foundational concepts of Artificial Intelligence and Machine Learning.

---

**Project Name:** Mini Alexa – Virtual AI Assistant   
**Programming Language:** Python 3  
**Interface:** Text-Based Command-Line Interface  
**Execution:** Offline