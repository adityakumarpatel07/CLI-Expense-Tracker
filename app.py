import pandas as pd
import altair as alt
import streamlit as st
from datetime import date

# --- Same File Handling Logic as main.py ---
def load_expenses():
    loaded_data = []
    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) == 4:
                    entry = {
                        "date": parts[0],
                        "item": parts[1],
                        "category": parts[2],
                        "amount": float(parts[3])
                    }
                    loaded_data.append(entry)
    except FileNotFoundError:
        pass
    return loaded_data

def save_expenses(expenses):
    with open("expenses.txt", "w") as file:
        for i in expenses:
            file.write(f"{i['date']},{i['item']},{i['category']},{i['amount']}\n")

def load_budget():
    try:
        with open("budget.txt", "r") as file:
            return float(file.read().strip())
    except (FileNotFoundError, ValueError):
        return 0.0

def save_budget(budget):
    with open("budget.txt", "w") as file:
        file.write(str(budget))

# --- Page Setup ---
st.set_page_config(page_title="Expense Tracker", page_icon="💰", layout="centered")
st.title("Personal Expense Tracker")

expenses = load_expenses()
budget = load_budget()

# --- Sidebar: Monthly Budget ---
st.sidebar.header("Monthly Budget")
new_budget = st.sidebar.number_input("Set Monthly Budget (Rs.)", min_value=0.0, value=float(budget), step=100.0)
if st.sidebar.button("Save Budget"):
    save_budget(new_budget)
    budget = new_budget
    st.sidebar.success(f"Budget saved: Rs. {budget}")

# --- Calculate Totals Manually ---
total_expense = 0.0
current_month = str(date.today())[:7]
monthly_total = 0.0

for i in expenses:
    total_expense += i["amount"]
    if i["date"][:7] == current_month:
        monthly_total += i["amount"]

col1, col2, col3 = st.columns(3)
col1.metric("Total Expense", f"Rs. {total_expense:.2f}")
col2.metric("This Month", f"Rs. {monthly_total:.2f}")
col3.metric("Monthly Budget", f"Rs. {budget:.2f}")

if budget > 0 and monthly_total > budget:
    st.error(f"Alert! Monthly budget crossed: Rs. {monthly_total:.2f} / Rs. {budget:.2f}")

st.divider()

# --- Tabs for Features ---
tab1, tab2, tab3, tab4 = st.tabs(["Add Expense", "View Expenses", "Category Total", "Delete Expense"])

with tab1:
    st.subheader("Add New Expense")
    category = st.selectbox("Category", ["Food", "Travel", "Study", "Shopping", "Other"])
    item = st.text_input("Expense Name")
    amount = st.number_input("Amount (Rs.)", min_value=0.0, step=10.0)
    if st.button("Add Expense"):
        if item.strip() == "" or amount <= 0:
            st.warning("Please enter a valid item name and amount greater than 0.")
        else:
            entry = {
                "date": str(date.today()),
                "item": item.strip(),
                "category": category,
                "amount": amount
            }
            expenses.append(entry)
            save_expenses(expenses)
            st.success(f"Added: {item} ({category}) - Rs. {amount}")
            st.rerun()

with tab2:
    st.subheader("All Expenses")
    if len(expenses) == 0:
        st.info("No expense found.")
    else:
        st.dataframe(expenses, use_container_width=True)

        category_totals = {}
        for i in expenses:
            cat = i["category"]
            if cat in category_totals:
                category_totals[cat] += i["amount"]
            else:
                category_totals[cat] = i["amount"]

        st.subheader("Category-wise Spending")
        chart_data = pd.DataFrame(
            list(category_totals.items()),
            columns=["Category", "Amount"]
        )
        chart = alt.Chart(chart_data).mark_bar().encode(
            x="Category",
            y="Amount"
        )
        st.altair_chart(chart, use_container_width=True)

with tab3:
    st.subheader("Category-wise Total")
    if len(expenses) == 0:
        st.info("No expense found.")
    else:
        target = st.selectbox("Select Category", ["Food", "Travel", "Study", "Shopping", "Other"], key="cat_filter")
        filtered = []
        cat_total = 0.0
        for i in expenses:
            if i["category"].lower() == target.lower():
                filtered.append(i)
                cat_total += i["amount"]
        if len(filtered) == 0:
            st.info(f"No expense found in {target}.")
        else:
            st.write(f"**Total for {target}: Rs. {cat_total:.2f}**")
            st.dataframe(filtered, use_container_width=True)

with tab4:
    st.subheader("Delete Expense")
    if len(expenses) == 0:
        st.info("No expense to delete.")
    else:
        options = []
        for idx in range(len(expenses)):
            i = expenses[idx]
            options.append(f"{idx + 1}. [{i['date']}] {i['item']} ({i['category']}) - Rs. {i['amount']}")
        selected = st.selectbox("Choose expense to delete", options)
        if st.button("Delete Selected"):
            num = int(selected.split(".")[0]) - 1
            removed = expenses.pop(num)
            save_expenses(expenses)
            st.success(f"Deleted: {removed['item']}")
            st.rerun()