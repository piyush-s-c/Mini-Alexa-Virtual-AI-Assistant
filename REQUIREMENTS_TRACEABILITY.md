# Mini Alexa – Requirements Traceability

## 1. Introduction

This document maps the functional requirements of the Mini Alexa Virtual AI Assistant to their corresponding implementation and testing.

The purpose is to verify that the project features are aligned with the original project requirements.

## 2. Requirements Traceability Matrix

| Requirement ID | Requirement Description | Implementation | Test Case |
|---|---|---|---|
| FR-01 | Greet the user and ask for their name. | Startup and greeting functions | TC-01, TC-02 |
| FR-02 | Remember the user's name during the session. | Session-based name handling | TC-02 |
| FR-03 | Display the current date. | Date function | TC-04, TC-28 |
| FR-04 | Display the current time. | Time function | TC-05 |
| FR-05 | Perform arithmetic operations. | Calculator function | TC-07 to TC-13 |
| FR-06 | Display random motivational quotes. | Quote function using random selection | TC-14, TC-17 |
| FR-07 | Display random jokes. | Joke function using random selection | TC-15, TC-17, TC-29 |
| FR-08 | Display random facts. | Fact function using random selection | TC-16, TC-17 |
| FR-09 | Provide a number guessing game with limited attempts. | Number guessing game | TC-18 to TC-21 |
| FR-10 | Display available commands and instructions. | Help function | Manual help test |
| FR-11 | Allow the user to exit gracefully. | Exit command handling | TC-23, TC-30 |
| FR-12 | Handle unknown commands with a friendly response. | Unknown-command handling | TC-22 |
| FR-13 | Provide time-based activity recommendations. | Rule-based recommendation function | TC-27 |
| FR-14 | Demonstrate a simplified perceptron. | Perceptron demonstration function | TC-24 to TC-26 |

## 3. Non-Functional Requirements

| Requirement | Description | Implementation |
|---|---|---|
| Programming Language | Python 3 | Python source code |
| User Interface | Text-based command-line interface | Terminal input and output |
| External Dependencies | No external libraries required | Python standard library |
| Network Access | No network calls | Offline execution |
| Error Handling | Handle invalid user inputs | Input validation and exception handling |
| Code Structure | Readable and organized code | Functions and meaningful names |

## 4. Technology Mapping

| Technology / Concept | Purpose |
|---|---|
| Python 3 | Main programming language |
| `random` | Random quotes, jokes, facts, and game numbers |
| `datetime` | Date and time operations |
| Conditional Statements | Decision-making and recommendations |
| Loops | Continuous interaction and game attempts |
| Functions | Code organization and reusability |
| Rule-Based Logic | Command recognition and recommendations |
| Perceptron | Basic artificial neuron demonstration |

## 5. Project Scope Compliance

The project follows the original text-based assistant requirements.

The following features are outside the current implementation scope:

- Voice recognition.
- Text-to-speech.
- External APIs.
- Internet connectivity.
- Third-party Python libraries.
- Persistent data storage.

These features may be considered for future versions.

## 6. Conclusion

The requirements traceability matrix connects the functional requirements to the implemented features and their associated test cases.

It provides a structured way to review project coverage and identify any requirements that still need verification.