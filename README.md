# CLI Expense Tracker

A lightweight, menu-driven Command-Line Interface (CLI) application built in Python to record, categorize, manage, and track daily personal expenses against a monthly budget with persistent local storage.

## Features
- **Add Categorized Expenses with Date Stamp:** Record expense items with categories (e.g., Food, Travel, Study), amounts, and automatic `YYYY-MM-DD` dates using Python's `datetime` module.
- **View & Delete Expenses:** Display complete expense history with dates and remove unwanted entries safely by serial number.
- **Category-wise Total:** Filter and calculate total expenditure for any category (case-insensitive matching).
- **Monthly Budget & Alert:** Set a persistent monthly budget (`budget.txt`) and receive an automatic alert if current month's spending crosses the limit.
- **Manual Total Calculation:** Computes total expenditure using custom iterative logic without relying on built-in shortcuts (`sum()`).
- **Input Validation & Persistence:** Handles non-numeric inputs gracefully (`try-except ValueError`) and persists records locally (`FileNotFoundError` safe).

## Tech Stack
- **Language:** Python 3 (Core Python, File I/O, Data Structures, Exception Handling, `datetime`)
- **Tools:** Git, GitHub, VS Code

## How to Run
1. Clone the repository:
   ```bash
   git clone [https://github.com/adityakumarpatel07/CLI-Expense-Tracker.git](https://github.com/adityakumarpatel07/CLI-Expense-Tracker.git)