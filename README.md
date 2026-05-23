# Expense Tracker

A simple command-line expense tracker built with Python.

This project allows users to add, view, delete, and summarize expenses directly in the terminal. Expenses are saved to a JSON file, so the data stays available after closing the program.

## Features

- Add new expenses
- Validate user input
- Show all expenses
- Show total spending
- Show spending by category
- Delete selected expenses
- Save and load data using a JSON file
- Simple terminal menu

## How It Works

Each expense is stored as a dictionary with three values:

- category
- name
- amount

All expenses are stored in a list and saved to `expenses.json`.

## Example expense:

json
{
    "category": "food",
    "name": "apple",
    "amount": 25.0
}

## How to Run
Clone the repository:
git clone <repository-url>
Open the project folder:
cd expense-tracker
Run the program:
python main.py

or on Windows:

py main.py
Menu Options
1 - Add expense
2 - Show expenses
3 - Show category totals
4 - Show total
5 - Delete expense
6 - Exit

## Example Output
food > apple - 25.00 czk
transport > bus ticket - 30.00 czk

Total amount of your expenses is 55.00 czk
Data Storage

Expenses are saved in a local JSON file called:

expenses.json

This file is created automatically when an expense is added.

## What I Learned

While building this project, I practiced:

Python functions
Lists and dictionaries
User input with input()
Input validation with try / except
Loops with while and for
Working with JSON files
Saving and loading data
Building a simple command-line menu
Basic project structure for GitHub

## Acknowledgment
Project built by me with guidance from an AI tutor. README drafted with AI assistance.