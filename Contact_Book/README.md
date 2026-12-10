# 📒 Contact Book – Python

A simple command-line Contact Book application built using Python. It allows users to manage their contacts through an interactive menu, with options to add, view, search, update, and delete contact information.

## ✨ Features

- **Add Contact:** Add a new contact with a name and a 10-digit phone number.
- **View Contacts:** Display all saved contacts.
- **Search Contact:** Find a contact by name.
- **Update Contact:** Update the phone number of an existing contact.
- **Delete Contact:** Remove a contact from the contact list.
- **Duplicate Prevention:** Prevents adding contacts with names that already exist.
- **Case-Insensitive Matching:** Contact names can be searched, updated, and deleted regardless of capitalization.
- **Input Validation:** Checks for empty names and validates phone numbers to ensure they contain exactly 10 digits.
- **Interactive Menu:** Provides a simple menu-driven interface for easy navigation.

## 🛠️ Concepts Used

This project helped me practice and apply the following Python concepts:

- Functions and modular programming
- Dictionaries and dictionary methods
- `if`, `elif`, and `else` statements
- `for` and `while` loops
- `break` statements
- `for-else` loops
- String methods such as `strip()`, `lower()`, and `isdigit()`
- Input validation
- List and dictionary iteration
- The `any()` built-in function
- Basic CRUD operations (Create, Read, Update, Delete)

## 🚀 Getting Started

### Prerequisites

- Python 3.x installed on your system.

### Run the Project

1. Clone the repository:

   ```bash
   git clone https://github.com/spdoshi23/python_practice.git
   ```

2. Navigate to the project directory:

   ```bash
   cd python_practice
   ```

3. Run the Contact Book program:

   ```bash
   python contact_book.py
   ```

## 📸 How It Works

When the program starts, it displays a menu with six options:

| Option | Operation |
|:---:|---|
| 1 | Add Contact |
| 2 | View All Contacts |
| 3 | Search Contact |
| 4 | Update Contact |
| 5 | Delete Contact |
| 6 | Exit |

Select an option by entering its corresponding number and follow the instructions displayed in the terminal.

## ⚠️ Note

- Contacts are stored in a Python dictionary while the program is running.
- The contact data resets to the predefined sample contacts when the program is restarted.
- Phone numbers must contain exactly 10 digits.
- Contact names are matched without considering capitalization.

## 🎯 Purpose

This project was built as part of my journey toward learning Python programming. The goal was to strengthen my understanding of core Python fundamentals by applying them to a practical, menu-driven application.

---

**Built with Python 🐍**