# CLI Expense Tracker

A lightweight, menu-driven Command-Line Interface (CLI) application built in Python to record, view, and calculate daily personal expenses with persistent local storage.

## Features
- **Add Expenses:** Record expense items along with their monetary values using structured key-value pairs (dictionaries).
- **View Expense History:** Display all recorded expenses in a clean, readable format.
- **Manual Total Calculation:** Computes total expenditure using custom iterative logic without relying on built-in aggregation shortcuts (`sum()`).
- **Persistent File Storage:** Automatically saves expense records to a local text file (`expenses.txt`) and reloads them upon startup using file handling (`read`/`write`) and exception handling (`try-except`).

## Tech Stack
- **Language:** Python 3 (Core Python, File I/O, Data Structures)
- **Tools:** Git, GitHub, VS Code

## How to Run
1. Clone the repository:
   ```bash
   git clone [https://github.com/adityakumarpatel07/CLI-Expense-Tracker.git](https://github.com/adityakumarpatel07/CLI-Expense-Tracker.git)