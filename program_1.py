"""Expense Tracker: a simple command-line app to track your spending."""

import json
from datetime import date
from pathlib import Path

DATA_FILE = Path("expenses.json")


def load_expenses():
    """Read saved expenses from disk (empty list if none yet)."""
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text())
    return []


def save_expenses(expenses):
    DATA_FILE.write_text(json.dumps(expenses, indent=2))


def add_expense(expenses):
    category = input("Category (food, travel, books...): ").strip().lower()
    try:
        amount = float(input("Amount (Rs.): "))
    except ValueError:
        print("❌ Please enter a valid number.")
        return
    expenses.append({"date": str(date.today()),
                    "category": category, "amount": amount})
    save_expenses(expenses)
    print("✅ Expense added!")


def show_all(expenses):
    if not expenses:
        print("No expenses yet.")
        return
    print(f"\n{'Date':<12}{'Category':<15}{'Amount':>10}")
    print("-" * 37)
    for e in expenses:
        print(f"{e['date']:<12}{e['category']:<15}{e['amount']:>10.2f}")


def show_summary(expenses):
    if not expenses:
        print("No expenses yet.")
        return
    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    print("\n📊 Spending by category")
    for category, total in sorted(totals.items(), key=lambda x: -x[1]):
        print(f"  {category:<15} Rs. {total:.2f}")
    print(f"\n💰 Total: Rs. {sum(totals.values()):.2f}")


def main():
    expenses = load_expenses()
    actions = {"1": add_expense, "2": show_all, "3": show_summary}

    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add expense\n2. View all\n3. Summary\n4. Quit")
        choice = input("Choose: ").strip()
        if choice == "4":
            print("Bye! 👋")
            break
        action = actions.get(choice)
        if action:
            action(expenses)
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
