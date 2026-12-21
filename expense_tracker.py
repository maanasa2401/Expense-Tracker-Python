
# EXPENSE TRACKER
# CODTECH TASK 3

import csv
import json
import os

expenses = []

# Add Expense
def add_expense():
    print("\n--- Add Expense ---")

    date = input("Enter date (DD-MM-YYYY): ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    description = input("Enter description: ")

    expense = {
        "Date": date,
        "Category": category,
        "Amount": amount,
        "Description": description
    }

    expenses.append(expense)

    print("\nExpense added successfully!")


# View Expenses
def view_expenses():
    print("\n--- Expense Details ---")

    if not expenses:
        print("No expenses found!")
    else:
        for i, expense in enumerate(expenses, 1):
            print("\nExpense", i)
            print("Date:", expense["Date"])
            print("Category:", expense["Category"])
            print("Amount: Rs.", expense["Amount"])
            print("Description:", expense["Description"])


# Calculate Total
def total_expenses():
    total = sum(item["Amount"] for item in expenses)
    print("\nTotal Expenses: Rs.", total)


# Save as CSV
def save_csv():
    with open("expenses.csv", "w", newline="") as file:
        fields = ["Date", "Category", "Amount", "Description"]

        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(expenses)

    print("\nExpenses saved to CSV successfully!")


# Save as JSON
def save_json():
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)

    print("\nExpenses saved to JSON successfully!")


# Load Previous Data
def load_data():
    global expenses

    if os.path.exists("expenses.json"):
        with open("expenses.json", "r") as file:
            expenses = json.load(file)


# Main Program
load_data()

while True:
    print("\n==============================")
    print("       EXPENSE TRACKER")
    print("==============================")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total Expenses")
    print("4. Save as CSV")
    print("5. Save as JSON")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expenses()

    elif choice == "4":
        save_csv()

    elif choice == "5":
        save_json()

    elif choice == "6":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Please try again.")
