# Expense Tracker (CLI & Web App)

A lightweight personal expense tracker built in Python with both a menu-driven **Command-Line Interface (`main.py`)** and an interactive **Streamlit Web Dashboard (`app.py`)** to record, categorize, visualize, and track daily expenses against a monthly budget.

**Live Demo:** [aditya-expense-tracker.streamlit.app](https://aditya-expense-tracker.streamlit.app)

## Features
- **Add Categorized Expenses with Date Stamp:** Record expense items with categories (`Food`, `Travel`, `Study`, `Shopping`, `Other`), amounts, and automatic `YYYY-MM-DD` dates using Python's `datetime` module.
- **View & Delete Expenses:** Browse complete expense history in a clean table (or CLI list) and remove unwanted entries safely.
- **Category-wise Total & Bar Chart:** Filter totals for any category (case-insensitive matching) and visualize category-wise spending with an Altair bar chart.
- **Monthly Budget & Alert:** Set a persistent monthly budget (`budget.txt`) and receive an automatic alert if current month's spending crosses the limit.
- **Manual Total Calculation:** Computes total expenditure using custom iterative logic without relying on built-in shortcuts (`sum()`).
- **Input Validation & Persistence:** Handles non-numeric inputs gracefully and persists records locally (`expenses.txt` and `budget.txt`).

## Tech Stack
- **Language:** Python 3 (Core Python, File I/O, Data Structures, Exception Handling, `datetime`)
- **Frontend & Visualization:** Streamlit, Altair, Pandas
- **Tools & Deployment:** Git, GitHub, VS Code, Streamlit Community Cloud

## How to Run Locally
1. Clone the repository:
   ```bash
   git clone [https://github.com/adityakumarpatel07/CLI-Expense-Tracker.git](https://github.com/adityakumarpatel07/CLI-Expense-Tracker.git)