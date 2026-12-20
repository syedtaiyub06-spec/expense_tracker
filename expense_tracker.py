"""Task 02: Expense tracker.

Records expenses (date, category, amount), totals spending by category
and saves everything to a CSV file you can open in a spreadsheet.
Run from the terminal:  python expense_tracker.py
"""

import csv
import os
from datetime import datetime

CSV_FILE = "expenses.csv"
FIELDS = ["date", "category", "amount"]


def validate_date(text):
    """Return the date as YYYY-MM-DD if valid, otherwise None."""
    try:
        return datetime.strptime(text.strip(), "%Y-%m-%d").strftime("%Y-%m-%d")
    except ValueError:
        return None


def validate_amount(text):
    """Return the amount as a float if it is a positive number, otherwise None."""
    try:
        amount = float(text.strip())
    except ValueError:
        return None
    if amount <= 0:
        return None
    return round(amount, 2)


def make_expense(date, category, amount):
    """Build one expense row as a dictionary."""
    return {"date": date, "category": category, "amount": amount}


def totals_by_category(expenses):
    """Return a dictionary of {category: total spent}."""
    totals = {}
    for row in expenses:
        category = row["category"]
        totals[category] = totals.get(category, 0) + row["amount"]
    return totals


def save_to_csv(expenses, filename=CSV_FILE):
    """Write all expenses to a CSV file."""
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(expenses)


def load_from_csv(filename=CSV_FILE):
    """Load existing expenses so saving doesn't overwrite earlier ones."""
    expenses = []
    if not os.path.exists(filename):
        return expenses
    with open(filename, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            date = validate_date(row.get("date", ""))
            amount = validate_amount(row.get("amount", ""))
            category = (row.get("category") or "").strip()
            if date and amount and category:
                expenses.append(make_expense(date, category, amount))
    return expenses


def add_expense(expenses):
    """Ask the user for one expense, check it, and add it to the list."""
    today = datetime.now().strftime("%Y-%m-%d")

    while True:
        raw = input(f"Date (YYYY-MM-DD, Enter for {today}): ").strip()
        date = validate_date(raw or today)
        if date:
            break
        print("Invalid date. Use the format YYYY-MM-DD, e.g. 2026-12-20.")

    while True:
        category = input("Category (e.g. food, transport): ").strip().lower()
        if category:
            break
        print("Category can't be empty.")

    while True:
        amount = validate_amount(input("Amount: "))
        if amount:
            break
        print("Invalid amount. Enter a number greater than 0, e.g. 12.50.")

    expenses.append(make_expense(date, category, amount))
    print(f"Added: {date} | {category} | {amount:.2f}")


def show_totals(expenses):
    """Print spending totals for each category."""
    if not expenses:
        print("No expenses recorded yet.")
        return
    totals = totals_by_category(expenses)
    print("\n--- Spending by category ---")
    for category, total in sorted(totals.items()):
        print(f"{category:<15} {total:>10.2f}")
    print("-" * 26)
    print(f"{'TOTAL':<15} {sum(totals.values()):>10.2f}")


def show_menu():
    print("\n=== Expense tracker ===")
    print("1. Add an expense")
    print("2. Show totals by category")
    print("3. Save to CSV")
    print("4. Save and quit")


def main():
    expenses = load_from_csv()
    if expenses:
        print(f"Loaded {len(expenses)} existing expense(s) from {CSV_FILE}.")

    while True:
        show_menu()
        choice = input("Choose 1-4: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_totals(expenses)
        elif choice == "3":
            save_to_csv(expenses)
            print(f"Saved {len(expenses)} expense(s) to {CSV_FILE}.")
        elif choice == "4":
            save_to_csv(expenses)
            print(f"Saved {len(expenses)} expense(s) to {CSV_FILE}. Goodbye!")
            break
        else:
            print("Please choose 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
