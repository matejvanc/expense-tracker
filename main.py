import json

# Adds a new expense from user input and validates the values
def add_expense():
    new_expense = {
    "category": input("Input category of expense: ").strip()
    }
    while new_expense["category"] == "":
        new_expense["category"] = input("Please enter category: ").strip()
    new_expense["name"] = input("Input name of expense: ").strip()
    while new_expense["name"] == "":
        new_expense["name"] = input("Please enter name: ").strip()
    while True:
        new_expense["amount"] = input("Input amount of expense: ")
        try:
            new_expense["amount"] = float(new_expense["amount"])
        except ValueError:
            print("Please enter a number: ")
            continue
        if new_expense["amount"] <= 0:
            print("Please enter amount greater than 0: ")
            continue
        break
    return new_expense

# Calculates the total amount of all expenses
def calculate_expenses(expense_list):
    total_amount = 0
    for expense in expense_list:
        total_amount += expense["amount"]
    return total_amount

# Calculates total spending for each category
def calculate_category_totals(expense_list):
    category_totals = {}
    for expense in expense_list:
        if expense["category"] not in category_totals:
            category_totals[expense["category"]] = 0
        category_totals[expense["category"]]  += expense["amount"]
    return category_totals

# Loads saved expenses from a JSON file
def load_expenses():
    try:
        with open("expenses.json", "r") as file:
            new_data = json.load(file)
        return new_data
    except FileNotFoundError:
        return []

# Saves expenses to a JSON file
def save_expenses(expense_list):
    with open("expenses.json", "w") as file:
        json.dump(expense_list, file, indent=4)

# Prints all expenses in a readable format
def print_expenses(expense_list):
    for expense in expense_list:
        print(f'{expense["category"]} > {expense["name"]} - {expense["amount"]:.2f} czk')

# Deletes one expense selected by the user
def delete_expense(expense_list):
    for  i, expense in enumerate(expense_list):
        print(f'{i + 1} | {expense["category"]} > {expense["name"]} - {expense["amount"]:.2f} czk')
    while True:
        del_input = input('Which expense do you want to delete?: ')
        try:
            del_input = int(del_input)
        except ValueError:
            print("Please enter a number")
            continue
        if del_input <=0 or del_input > len(expense_list):
            print("Please enter existing expense number")
            continue
        break
    del_index = del_input - 1
    print(f'{del_index + 1} | {expense_list[del_index]["category"]} > {expense_list[del_index]["name"]} - {expense_list[del_index]["amount"]:.2f} czk deleted') 
    del expense_list[del_index]
    save_expenses(expense_list)

# Prints total spending grouped by category
def print_category(category_list):
    for category, amount in category_list.items():
        print(f'Category {category}, total - {amount:.2f} czk')
        
# Load saved expenses when the program starts
expenses = load_expenses()

# Main program menu
while True:
    print()
    print("1 - Add expense\n"
    "2 - Show expenses\n"
    "3 - Show category totals\n"
    "4 - Show total\n"
    "5 - Delete expense\n" \
    "6 - Exit")
    print()
    choice = input("Choose option: ").strip()
    print()
    if choice == "1":
        new_expense = add_expense()
        expenses.append(new_expense)
        save_expenses(expenses)
        print()
        print("Expense added")
    elif choice == "2":
        if not expenses:
            print("No expenses yet")
        else:
            print_expenses(expenses)
    elif choice == "3":
        if not expenses:
            print("No expenses yet")
        else:
            category_totals = calculate_category_totals(expenses)
            print_category(category_totals)
    elif choice == "4":
        if not expenses:
            print("No expenses yet")
        else:
            total_amount = calculate_expenses(expenses)
            print(f'Total amount of your expenses is {total_amount:.2f} czk')

    elif choice == "5":
        if not expenses:
            print("No expenses yet")
        else:
            delete_expense(expenses)
    elif choice == "6":
        print("Exit")
        break
    else: print("Wrong choice")
