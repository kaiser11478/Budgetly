ABHISHEK TANDAN
Reg No: 25BHI10097
DATE OF SUBMISSION – 25 NOV 2025
FACULTY – Dr. SASMITA PADHY

PROJECT FINAL SUBMISSION REPORT
BUDGETLY – EXPENSE MANAGER

Introduction

Brief overview of the project purpose: creating a simple command-line expense manager to practice Python programming basics, loops, list handling, conditional logic, and user-driven menu-based applications.

Problem Statement

Develop a terminal-based program that allows a user to add expenses, view all previous entries, and calculate the total amount spent. The goal is to apply foundational programming concepts like loops, conditionals, and input handling to build a functional, real-world mini-application.

Functional Requirements

-Accept user input for expense amount and description
-Store each expense entry in a list
-Display all recorded expenses in order
-Calculate and show the total expenditure
-Provide a menu-driven interface for repeated use
-Allow the user to exit the program safely

Non-functional Requirements

-Runs on a standard Python 3 interpreter with no additional modules
-Must be easy to understand and operate via command-line
-Should handle basic invalid menu choices gracefully
-Should remain lightweight and beginner-friendly

System Architecture

-Simple script-based architecture using one Python file containing:
-Menu display section
-Expense input section
-Expense list display section
-Total calculation section
-Loop control structure for continuous use

Design Diagrams

-Use Case Diagram:
User → Add Expense, View Expenses, Show Total, Exit

-Workflow Diagram:
Start → Display Menu → User Input → Perform Action → Return to Menu → Exit

-Sequence Diagram:
User input → Program processes choice → Updates list or displays output → Returns result

-Class/Component Diagram:
(Not applicable; project uses a single Python script with logical sections)

-ER Diagram:
Not applicable since no database or external storage is used

Design Decisions & Rationale

-Chose a console interface for simplicity and ease of execution
-Used a list to store expenses because it is simple and effective for small programs
-Implemented a while True loop to provide continuous menu options
-Used basic if-elif-else structure to keep decision logic clean and readable

Implementation Details

-Python script using only built-in functions
-input() used for reading user choices and expense data
-Expenses stored as tuples or lists inside a main list
-Loop-driven menu system for repeated operations
-Simple calculations using sum() and iteration

Testing Approach

-Tested with various valid expense values and descriptions
-Verified that entries appear correctly in the expense list
-Checked that total calculation is accurate
-Tested menu behavior with valid and invalid inputs
-Ensured program loops until exit is selected

Challenges Faced

-Ensuring a clean and readable menu without clutter
-Managing user input errors such as entering letters instead of numbers
-Maintaining a simple structure without using external modules

Learnings & Key Takeaways

-Improved understanding of loops and conditionals
-Practiced list handling and dynamic data storage
-Learned to design a menu-driven application structure
-Gained confidence in building small real-world utility programs in Python

Future Enhancements

-Add file saving/loading to store expenses permanently
-Categorize expenses (food, travel, etc.)
-Add monthly and weekly summaries
-Implement a password or login system
-Build a GUI version using Tkinter

References

-Python official documentation
-Course lecture notes on loops and conditionals
-Examples from basic program design exercises