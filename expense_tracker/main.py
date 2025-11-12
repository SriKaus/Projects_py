# main.py
from  db import create_table, add_expense, get_all_expenses, get_summary
from datetime import datetime

def show_menu():
    print("\n=== Personal Expense Tracker ===")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Summary")
    print("4. Exit")

def handle_add_expense():
    category = input("Category (Food, Travel, etc): ")
    amount = float(input("Amount: ₹"))
    description = input("Description (optional): ")
    date = input("Date (YYYY-MM-DD) [Leave blank for today]: ")
    if not date:
        date = datetime.now().strftime('%Y-%m-%d')
    add_expense(category, amount, description, date)
    print("Expense added successfully.")

def handle_view_expenses():
    expenses = get_all_expenses()
    print("\n--- All Expenses ---")
    for exp in expenses:
        print(f"{exp[0]} | {exp[1]} | ₹{exp[2]} | {exp[3]} | {exp[4]}")

def handle_summary():
    summary = get_summary()
    print("\n--- Summary by Category ---")
    for cat, total in summary:
        print(f"{cat}: ₹{total}")

if __name__ == "__main__":
    create_table()
    while True:
        show_menu()
        choice = input("Choose an option (1-4): ")
        if choice == '1':
            handle_add_expense()
        elif choice == '2':
            handle_view_expenses()
        elif choice == '3':
            handle_summary()
        elif choice == '4':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
