
import csv
from pathlib import Path

FILE_NAME = "expenses.csv"
FIELDS = ["Date", "Category", "Description", "Amount"]


def create_file():
    if not Path(FILE_NAME).exists():
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(FIELDS)


def add_expense():
    print("\n--- ADD EXPENSE ---")

    date = input("Enter date (DD-MM-YYYY): ")
    category = input("Enter category: ")
    description = input("Enter description: ")

    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be positive!")
            return
    except ValueError:
        print("Invalid amount!")
        return

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, description, amount])

    print("Expense added successfully!")


def view_expenses():
    print("\n--- ALL EXPENSES ---")

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        expenses = list(reader)

    if not expenses:
        print("No expenses found!")
        return

    total = 0

    for expense in expenses:
        print(expense)
        total += float(expense["Amount"])

    print("Total Expenses:", total)


def filter_expenses():
    category = input("Enter category to search: ").lower()

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        found = False

        for expense in reader:
            if expense["Category"].lower() == category:
                print(expense)
                found = True

        if not found:
            print("No expenses found in this category!")


def summary():
    totals = {}

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for expense in reader:
            category = expense["Category"]
            amount = float(expense["Amount"])

            totals[category] = totals.get(category, 0) + amount

    print("\n--- CATEGORY SUMMARY ---")

    if not totals:
        print("No expenses available!")
        return

    for category, amount in totals.items():
        print(category, ":", amount)

    print("Grand Total:", sum(totals.values()))


def main():
    create_file()

    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Filter by Category")
        print("4. Summary Statistics")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            filter_expenses()
        elif choice == "4":
            summary()
        elif choice == "5":
            print("Thank you!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
