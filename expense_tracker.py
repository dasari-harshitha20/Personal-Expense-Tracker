import csv
import os
from datetime import datetime

FILE = "expenses.csv"

FIELDS = ["date", "category", "description", "amount"]


# Create CSV file if it does not exist
if not os.path.exists(FILE):
    with open(FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()


# Load expenses from CSV
def load_expenses():
    try:
        with open(FILE, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            return list(reader)

    except FileNotFoundError:
        return []


# Save expense to CSV
def save_expense(row):
    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow(row)


# Add new expense
def add_expense():

    print("\n--- ADD NEW EXPENSE ---")

    while True:
        date = input("Enter date (YYYY-MM-DD): ")

        try:
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date! Try again.")

    category = input("Enter category: ").strip().title()
    description = input("Enter description: ").strip()

    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount < 0:
                print("Amount cannot be negative!")
            else:
                break

        except ValueError:
            print("Enter a valid amount.")

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": str(amount)
    }

    save_expense(expense)

    print("\nExpense added successfully!")


# View all expenses
def view_expenses():

    print("\n--- ALL EXPENSES ---")

    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    print(f"{'Date':<15}{'Category':<15}{'Description':<20}{'Amount':>10}")
    print("-" * 60)

    for expense in expenses:
        print(
            f"{expense['date']:<15}"
            f"{expense['category']:<15}"
            f"{expense['description']:<20}"
            f"{expense['amount']:>10}"
        )


# Filter expenses
def filter_expenses():

    print("\n--- FILTER EXPENSES ---")
    print("1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Enter your choice: ")

    expenses = load_expenses()

    if choice == "1":

        category = input("Enter category: ").strip().title()

        filtered = [
            e for e in expenses
            if e["category"].lower() == category.lower()
        ]

    elif choice == "2":

        month = input("Enter month (YYYY-MM): ")

        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            print("Invalid month format!")
            return

        filtered = [
            e for e in expenses
            if e["date"][:7] == month
        ]

    else:
        print("Invalid choice!")
        return

    if not filtered:
        print("No matching expenses found.")
        return

    print("\n--- FILTERED EXPENSES ---")

    for expense in filtered:
        print(
            expense["date"],
            expense["category"],
            expense["description"],
            expense["amount"]
        )


# Category summary
def expense_summary():

    print("\n--- EXPENSE SUMMARY ---")

    expenses = load_expenses()

    if not expenses:
        print("No expenses available.")
        return

    totals = {}

    grand_total = 0
    biggest_expense = 0
    biggest_details = None

    for expense in expenses:

        category = expense["category"]
        amount = float(expense["amount"])

        totals[category] = totals.get(category, 0) + amount

        grand_total += amount

        if amount > biggest_expense or biggest_details is None:
            biggest_expense = amount
            biggest_details = expense

    print("\nCategory-wise Spending:")

    for category, total in totals.items():
        print(f"{category}: Rs. {total:.2f}")

    print(f"\nGrand Total: Rs. {grand_total:.2f}")

    print("\nBiggest Single Expense:")
    print(biggest_details["description"])
    print(f"Amount: Rs. {biggest_expense:.2f}")


# Main menu
def main():

    while True:

        print("\n================================")
        print("     PERSONAL EXPENSE TRACKER")
        print("================================")

        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Quit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            expense_summary()

        elif choice == "5":
            print("\nThank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please try again.")


# Run program
if __name__ == "__main__":
    main()
