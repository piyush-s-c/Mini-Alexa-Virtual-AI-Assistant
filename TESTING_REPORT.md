# Mini Alexa – Test Cases and Testing Results

**Project:** Virtual AI Assistant (Mini Alexa)  
**Language:** Python 3  
**Interface:** Text-Based Command-Line Terminal  
**Testing Method:** Manual Functional Testing  
**Version:** 1.0

---

## 1. Introduction

This document describes the test cases and testing results for the Mini Alexa Virtual AI Assistant.

The purpose of testing is to verify that the assistant starts correctly, accepts user commands, performs calculations, provides predefined responses, handles invalid inputs, runs the number guessing game, generates time-based recommendations, and demonstrates a simplified perceptron.

The project follows a text-based, offline approach using Python's standard library.

## 2. Testing Objectives

The main objectives of testing are:

- Verify that the assistant starts and greets the user.
- Check whether the assistant accepts and remembers the user's name during the session.
- Test date and time commands.
- Verify arithmetic operations and error handling.
- Test motivational quotes, jokes, and facts.
- Verify the number guessing game.
- Test unknown commands and graceful program exit.
- Validate perceptron inputs and calculations.
- Verify time-based recommendations.
- Test supported natural-language commands.
- Check that invalid inputs are handled without unexpected program termination.

## 3. Test Environment

| Parameter | Details |
|---|---|
| Operating System | Windows |
| Programming Language | Python 3 |
| Code Editor | Visual Studio Code |
| User Interface | Command-Line Terminal |
| External Libraries | None |
| Python Modules | `random`, `datetime` |
| Testing Type | Manual Functional Testing |
| Execution Mode | Offline |

## 4. Test Cases and Testing Results

### A. Startup and Basic Commands

| Test ID | Test Case | Test Input / Action | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| TC-01 | Startup | Run `python main_prd.py` | Assistant starts and asks for the user's name. | Assistant started and asked for the user's name. | Passed |
| TC-02 | Name Handling | Enter `Piyush` | Assistant greets the user using the entered name. | Assistant greeted the user using the entered name. | Passed |
| TC-03 | Greeting | Enter `hello` | A friendly greeting is displayed. | A friendly greeting was displayed. | Passed |
| TC-04 | Date | Enter `date` | Current date is displayed. | Current date was displayed. | Passed |
| TC-05 | Time | Enter `time` | Current time is displayed. | Current time was displayed. | Passed |
| TC-06 | Date and Time | Enter `datetime` | Current date and time are displayed. | Current date and time were displayed. | Passed |

### B. Calculator

| Test ID | Test Case | Test Input / Action | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| TC-07 | Addition | Calculate `10 + 5` | Result is `15`. | Result was `15`. | Passed |
| TC-08 | Subtraction | Calculate `10 - 5` | Result is `5`. | Result was `5`. | Passed |
| TC-09 | Multiplication | Calculate `10 * 5` | Result is `50`. | Result was `50`. | Passed |
| TC-10 | Division | Calculate `10 / 2` | Result is `5`. | Result was `5`. | Passed |
| TC-11 | Division by Zero | Calculate `10 / 0` | An error message is displayed without crashing the program. | Division-by-zero error was handled without a crash. | Passed |
| TC-12 | Nonnumeric Input | Enter `abc` at a number prompt. | Invalid-number message is displayed. | Invalid-number message was displayed. | Passed |
| TC-13 | Invalid Operator | Enter `%` as the operator. | Invalid-operation message is displayed. | Invalid-operation message was displayed. | Passed |

### C. Random Responses

| Test ID | Test Case | Test Input / Action | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| TC-14 | Motivational Quote | Enter `quote` | A quote from the predefined list is displayed. | A predefined quote was displayed. | Passed |
| TC-15 | Joke | Enter `joke` | A joke from the predefined list is displayed. | A predefined joke was displayed. | Passed |
| TC-16 | Fact | Enter `fact` | A fact from the predefined list is displayed. | A predefined fact was displayed. | Passed |
| TC-17 | Response Variety | Repeat `quote`, `joke`, and `fact` commands. | Different responses are available in each category. | Response variety was tested and reported successful. | Passed |

### D. Number Guessing Game

| Test ID | Test Case | Test Input / Action | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| TC-18 | Start Game | Enter `game` | Game starts with a secret number between 1 and 100 and seven valid attempts. | Guessing game started successfully. | Passed |
| TC-19 | Guess Too Low | Enter a valid guess below the secret number. | Assistant suggests guessing higher. | Higher hint was displayed. | Passed |
| TC-20 | Guess Too High | Enter a valid guess above the secret number. | Assistant suggests guessing lower. | Lower hint was displayed. | Passed |
| TC-21 | Invalid Guess | Enter `abc` during the game. | Invalid-input message appears and the game continues. | Invalid input was handled and the game continued. | Passed |

### E. Error Handling and Exit

| Test ID | Test Case | Test Input / Action | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| TC-22 | Unknown Command | Enter `xyz` | Friendly fallback message is displayed. | Friendly fallback message was displayed. | Passed |
| TC-23 | Exit Command | Enter `exit` | Goodbye message appears and the program closes gracefully. | Program exited with a goodbye message. | Passed |
| TC-24 | Invalid Perceptron Input | Enter `abc` for a binary input. | Invalid-input message is displayed. | Invalid input was handled. | Passed |
| TC-25 | Non-Binary Input | Enter `2` for a binary input. | Input is rejected; only `0` or `1` is accepted. | Non-binary input was rejected. | Passed |

### F. Perceptron and Recommendations

| Test ID | Test Case | Test Input / Action | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| TC-26 | Perceptron Calculation | Inputs: `1`, `0`; weights: `2`, `3`; bias: `-1`. | Weighted sum is `1` and output is `1`. | Expected weighted sum and output were obtained. | Passed |
| TC-27 | Time-Based Recommendation | Enter `recommend` and check the recommendation. | Activity suggestion corresponds to the current time of day. | Recommendation behavior was tested and reported successful. | Passed |
| TC-28 | Natural-Language Date | Enter `what is the date?` | Current date is displayed. | Current date was displayed. | Passed |
| TC-29 | Natural-Language Joke | Enter `tell me a joke` | A joke is displayed. | A joke was displayed. | Passed |
| TC-30 | Exit Aliases | Test `quit` and `bye` in separate runs. | Both commands close the program gracefully. | Both exit aliases were tested and reported successful. | Passed |

## 5. Perceptron Calculation Verification

The project includes a simplified perceptron demonstration to explain the basic working of an artificial neuron.

The perceptron uses two binary inputs, two weights, and one bias value.

**Given:**

- Input \(x_1 = 1\)
- Input \(x_2 = 0\)
- Weight \(w_1 = 2\)
- Weight \(w_2 = 3\)
- Bias \(b = -1\)

**Formula:**

Weighted Sum:

\[
z = (x_1 \times w_1) + (x_2 \times w_2) + b
\]

**Calculation:**

\[
z = (1 \times 2) + (0 \times 3) + (-1)
\]

\[
z = 2 + 0 - 1
\]

\[
z = 1
\]

**Activation Function:**

- If the weighted sum is greater than or equal to zero, output is `1`.
- If the weighted sum is less than zero, output is `0`.

Since the weighted sum is `1`, the perceptron output is:

\[
\boxed{Output = 1}
\]

This test demonstrates the basic forward calculation of a simplified artificial neuron. It is a demonstration and does not involve model training.

## 6. Test Summary

| Parameter | Result |
|---|---:|
| Total Test Cases | 30 |
| Passed Test Cases | 30 |
| Failed Test Cases | 0 |
| Remaining Test Cases | 0 |
| Reported Pass Rate | 100% |

**Pass Rate Formula:**

\[
Pass\ Rate = \frac{Passed\ Test\ Cases}{Total\ Test\ Cases} \times 100
\]

**Calculation:**

\[
Pass\ Rate = \frac{30}{30} \times 100 = 100\%
\]

According to the recorded test results, all 30 test cases passed.

## 7. Testing Conclusion

The Mini Alexa Virtual AI Assistant was tested against 30 functional test cases covering startup, user personalization, date and time commands, arithmetic operations, predefined responses, number guessing, error handling, graceful exit, natural-language commands, time-based recommendations, and the perceptron demonstration.

According to the recorded testing results, all 30 test cases passed, with no reported failures.

The testing demonstrates the working of the implemented features in the tested scenarios.

The project also demonstrates fundamental concepts of:

- Python programming.
- Rule-based systems.
- Keyword-based command recognition.
- User interaction.
- Conditional statements and loops.
- Random number generation.
- Exception handling.
- Basic artificial intelligence concepts.
- Simplified perceptron calculations.

## 8. Final Remarks

The project was developed as a text-based, offline virtual assistant using Python's standard library.

The testing report records the functional behavior of the application and provides a reference for evaluating the implemented features.

---

**Project:** Mini Alexa – Virtual AI Assistant  
**Project Number:** Project 1  
**Document:** Test Cases and Testing Results  
**Version:** 1.0