"""Simple command-line expense tracker that saves to a CSV file."""
import csv
from datetime import date
from pathlib import Path

FILE = Path("expenses.csv")


def add_expense():
    item = input("Item: ").strip()
    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("Please enter a number.")
        return
    with FILE.open("a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([date.today().isoformat(), item, amount])
    print("Saved.")


def show_expenses():
    if not FILE.exists():
        print("No expenses yet.")
        return
    total = 0.0
    with FILE.open(newline="", encoding="utf-8") as f:
        for day, item, amount in csv.reader(f):
            print(f"{day}  {item:<20} {float(amount):>10.2f}")
            total += float(amount)
    print(f"Total: {total:.2f}")


def main():
    actions = {"1": add_expense, "2": show_expenses}
    while True:
        choice = input("\n1) Add  2) Show  3) Quit: ").strip()
        if choice == "3":
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()