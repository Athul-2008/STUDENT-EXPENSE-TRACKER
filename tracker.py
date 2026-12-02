"""Student Expense Tracker and Analyser: record expenses in a CSV file and analyse them."""
import os
import sys
from datetime import date
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

FILE = "expenses.csv"
OUT = "reports"
CATEGORIES = ["Food", "Travel", "Books", "Entertainment", "Rent", "Other"]
COLS = ["Date", "Category", "Amount", "Note"]


def load():
    if not os.path.exists(FILE):
        pd.DataFrame(columns=COLS).to_csv(FILE, index=False)
    df = pd.read_csv(FILE)
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    return df


def add_expense():
    print("Categories:", ", ".join(f"{i+1}.{c}" for i, c in enumerate(CATEGORIES)))
    try:
        cat = CATEGORIES[int(input("Choose category number: ")) - 1]
        amount = float(input("Amount (Rs): "))
    except (ValueError, IndexError):
        print("Invalid input. Expense not saved.")
        return
    if amount <= 0:
        print("Amount must be positive.")
        return
    d = input("Date (YYYY-MM-DD, Enter for today): ").strip() or str(date.today())
    note = input("Note (optional): ").strip()
    pd.DataFrame([[d, cat, amount, note]], columns=COLS).to_csv(FILE, mode="a", header=False, index=False)
    print("Expense saved.")


def summary():
    df = load()
    if df.empty:
        print("No expenses recorded yet.")
        return
    print(f"\nTotal spent: Rs {df['Amount'].sum():.2f}")
    print("\nBy category:\n", df.groupby("Category")["Amount"].sum().sort_values(ascending=False).round(2))
    df["Week"] = df["Date"].dt.to_period("W").astype(str)
    print("\nBy week:\n", df.groupby("Week")["Amount"].sum().round(2))
    top = df.groupby("Category")["Amount"].sum().idxmax()
    print(f"\nInsight: highest spending is on '{top}'. Consider setting a limit for it.")


def charts():
    df = load()
    if df.empty:
        print("No expenses recorded yet.")
        return
    os.makedirs(OUT, exist_ok=True)
    cat = df.groupby("Category")["Amount"].sum().sort_values(ascending=False)
    cat.plot(kind="bar", color="steelblue", title="Spending by Category")
    plt.ylabel("Rs"); plt.tight_layout(); plt.savefig(f"{OUT}/category.png", dpi=150); plt.close()
    week = df.groupby(df["Date"].dt.to_period("W").astype(str))["Amount"].sum()
    week.plot(kind="line", marker="o", title="Weekly Spending")
    plt.ylabel("Rs"); plt.tight_layout(); plt.savefig(f"{OUT}/weekly.png", dpi=150); plt.close()
    print(f"Charts saved in '{OUT}/'")


def budget_check():
    df = load()
    try:
        budget = float(input("Monthly budget (Rs): "))
    except ValueError:
        print("Invalid amount.")
        return
    this = df[df["Date"].dt.to_period("M") == pd.Timestamp.today().to_period("M")]["Amount"].sum()
    left = budget - this
    print(f"Spent this month: Rs {this:.2f} | Remaining: Rs {left:.2f}")
    print("Over budget!" if left < 0 else f"Used {this / budget * 100:.0f}% of budget.")


def main():
    menu = {"1": ("Add expense", add_expense), "2": ("View summary", summary),
            "3": ("Generate charts", charts), "4": ("Budget check", budget_check)}
    while True:
        print("\n=== Student Expense Tracker ===")
        for k, (name, _) in menu.items():
            print(f"{k}. {name}")
        print("5. Exit")
        choice = input("Select: ").strip()
        if choice == "5":
            sys.exit("Goodbye!")
        menu.get(choice, (None, lambda: print("Invalid choice.")))[1]()


if __name__ == "__main__":
    main()
