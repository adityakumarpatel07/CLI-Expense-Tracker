from datetime import date
def save_expenses(expense):
    with open("expenses.txt","w") as file:
        for i in expense:
            file.write(f"{i['date']},{i['item']},{i['category']},{i['amount']}\n")

def load_expenses():
    loaded_data=[]
    try:
        with open("expenses.txt","r") as file:
            for line in file:
                parts=line.strip().split(",")
                entry = {"date": parts[0], "item": parts[1], "category": parts[2], "amount": float(parts[3])}
                loaded_data.append(entry)
            
    except FileNotFoundError:
        pass

    return loaded_data

def add_expense(expense, budget):
    category=input("Enter category (e.g., Food, Travel, Study): ")
    item=input("Enter the name of expense: ")
    try:
        amount = float(input("Enter Amount: "))
    except ValueError:
        print("Invalid amount! Please enter a number.")
        return
    today = str(date.today())
    entry = {"date": today, "item": item, "category": category, "amount": amount}
    expense.append(entry)
    save_expenses(expense)
    if budget > 0:
        current_month = str(date.today())[:7]  # '2026-12'
        monthly_total = 0
        for i in expense:
            if i['date'][:7] == current_month:
                monthly_total += i['amount']
        if monthly_total > budget:
            print(f"Alert! Monthly budget crossed: Rs. {monthly_total} / Rs. {budget}")

def view_expense(expense):
    if len(expense)==0:
        print("No expense found.")

    else:
        for i in expense:
            print(f"[{i['date']}] {i['item']} ({i['category']}) - Rs. {i['amount']}")

def view_total(expense):
    total=0
    for i in expense:
            total+=i["amount"]

    print("Your total expense is:",total)

def delete_expense(expense):
    if len(expense) == 0:
        print("No expense to delete.")
        return

    for idx in range(len(expense)):
        i = expense[idx]
        print(f"{idx+1}. [{i['date']}] {i['item']} ({i['category']}) - Rs. {i['amount']}")
        
    try:
        num = int(input("Enter number to delete expense: "))
        if 1 <= num <= len(expense):
            removed = expense.pop(num - 1)
            save_expenses(expense)
            print(f"Deleted: {removed['item']}")
        else:
            print("Invalid number! Choose from the list.")
    except ValueError:
        print("Invalid input! Please enter a number.")

def category_total(expense):
    if len(expense) == 0:
        print("No expense found.")
        return

    target = input("Enter category name: ")
    total = 0
    found = False
    for i in expense:
        if i['category'].lower() == target.lower():
            print(f"{i['item']} - Rs. {i['amount']}")
            total += i['amount']
            found = True
    if found == False:
        print("No expense found in this category.")

    else:
        print(f"Total for {target}: Rs. {total}")

def load_budget():
    try:
        with open("budget.txt", "r") as file:
            return float(file.read().strip())
    except (FileNotFoundError, ValueError):
        return 0.0

def save_budget(budget):
    with open("budget.txt", "w") as file:
        file.write(str(budget))

def set_budget(budget):
    try:
        new_budget = float(input("Enter monthly budget: "))
        if new_budget >= 0:
            save_budget(new_budget)
            print(f"Monthly budget set to: Rs. {new_budget}")
            return new_budget
        else:
            print("Budget cannot be negative.")
    except ValueError:
        print("Invalid input! Please enter a number.")
    return budget

expense=load_expenses()
budget=load_budget()
while True:
    print("1. Add Expense, 2. View Expense, 3. View Total, 4. Delete Expense, 5. Category Total, 6. Set Monthly Budget, 7. Exit")
    choice=input("Enter your choice: ")
    
    if choice=="1":                    
        add_expense(expense,budget)
    
    elif choice=="2":
        view_expense(expense)

    elif choice=="3":
        view_total(expense)

    elif choice=="4":
        delete_expense(expense)

    elif choice=="5":
        category_total(expense)

    elif choice=="6":
        budget = set_budget(budget)
    elif choice=="7":
        break

    else:
        print("Invalid choice!")