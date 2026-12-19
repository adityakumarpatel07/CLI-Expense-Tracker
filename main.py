def save_expenses(expense):
    with open("expenses.txt","w") as file:
        for i in expense:
            file.write(f"{i['item']},{i['category']},{i['amount']}\n")

def load_expenses():
    loaded_data=[]
    try:
        with open("expenses.txt","r") as file:
            for line in file:
                parts=line.strip().split(",")
                entry={"item":parts[0],"category":parts[1],"amount":float(parts[2])}
                loaded_data.append(entry)
            
    except FileNotFoundError:
        pass

    return loaded_data

def add_expense(expense):
    category=input("Enter category (e.g., Food, Travel, Study): ")
    item=input("Enter the name of expense: ")
    try:
        amount = float(input("Enter Amount: "))
    except ValueError:
        print("Invalid amount! Please enter a number.")
        return
    entry={"item":item,"category":category,"amount":amount}
    expense.append(entry)
    save_expenses(expense)

def view_expense(expense):
    if len(expense)==0:
        print("No expense found.")

    else:
        for i in expense:
            print(f"{i['item']} ({i['category']}) - Rs. {i['amount']}")

def view_total(expense):
    total=0
    for i in expense:
            total+=i["amount"]

    print("Your total expense is:",total)


expense=load_expenses()
while True:
    print("1. Add Expense, 2. View Expense, 3. view Total, 4. Exit")
    choice=input("Enter your choice: ")
    
    if choice=="1":                    
        add_expense(expense)
    
    elif choice=="2":
        view_expense(expense)

    elif choice=="3":
        view_total(expense)

    elif choice=="4":
        break

    else:
        print("Invalid choice!")