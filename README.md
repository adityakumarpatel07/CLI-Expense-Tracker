# CLI Expense Tracker

A lightweight, menu-driven Command-Line Interface (CLI) application built in Python to record, categorize, view, and calculate daily personal expenses with persistent local storage.

## Features
- **Add Categorized Expenses:** Record expense items along with their categories (e.g., Food, Travel, Study) and monetary values using structured key-value pairs (dictionaries).
- **Input Validation:** Handles non-numeric amount entries gracefully using `try-except ValueError` to prevent crashes.
- **View Expense History:** Display all recorded expenses cleanly with their category and amount.
- **Manual Total Calculation:** Computes total expenditure using custom iterative logic without relying on built-in aggregation shortcuts (`sum()`).
- **Persistent File Storage:** Automatically saves expense records to a local text file (`expenses.txt`) and reloads them upon startup using file handling (`read`/`write`) and exception handling (`FileNotFoundError`).

## Tech Stack
- **Language:** Python 3 (Core Python, File I/O, Data Structures, Exception Handling)
- **Tools:** Git, GitHub, VS Code

## How to Run
1. Clone the repository:
   ```bash
   git clone [https://github.com/adityakumarpatel07/CLI-Expense-Tracker.git](https://github.com/adityakumarpatel07/CLI-Expense-Tracker.git)