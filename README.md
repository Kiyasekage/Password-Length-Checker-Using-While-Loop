# Password-Length-Checker-Using-While-Loop
Simple Python program that checks password length with a limited number of attempts, using while loop

# Password Scanner (Python)

## Overview

This is a simple Python program that simulates a basic password validation system.

The program checks whether a password meets a minimum length requirement.
Users are given up to **3 attempts** to enter a valid password.

This project was created as a beginner Python exercise to practice:

* conditional statements
* While loop
* user input handling
* basic program logic


## Password Criteria

A valid password must:

* contain **more than 8 characters**
* be entered within **3 attempts**

If the password meets the criteria, the program confirms the user.

If all attempts are used and the password is still invalid, the program will display a failure message.


## How It Works

1. The program asks for a **username**.
2. The user enters a **password**.
3. The system checks the password length.
4. If the password is invalid, the user gets **3 attempts** to try again.
5. If the password meets the criteria, access is confirmed.



## Example Output


Welcome to password scanner
Criteria : >8 character & 3 attempts

Username : Alex
Password : 123

You have 3 attempt(s) left
Password : 123

You have 2 attempt(s) left
Password : 123

You have 1 attempt(s) left
Password : 123

Hi Alex, you have failed to enter the correct password according to the criteria


## Technologies Used

* Python 3


## Learning Purpose

This project is part of my learning journey in Python and cybersecurity fundamentals.
It demonstrates simple authentication logic and attempt limitation, concepts commonly used in login systems.



