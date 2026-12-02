import csv
import os

DATA_DIR = "data"
EXPENSES_CSV = os.path.join(DATA_DIR, "expenses.csv")
expenses = {}

def load_expenses():
    expenses.clear()
    if not os.path.exists(EXPENSES_CSV):
        return expenses
    with open(EXPENSES_CSV, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            roll_no = row["roll_no"].strip()
            title = row["title"].strip()
            amount = float(row["amount"])
            expenses.setdefault(roll_no, []).append({"title": title, "amount": amount})
    return expenses

def save_expenses():
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(EXPENSES_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["roll_no", "title", "amount"])
        writer.writeheader()
        for roll_no, items in expenses.items():
            for item in items:
                writer.writerow({
                    "roll_no": roll_no,
                    "title": item["title"],
                    "amount": item["amount"],
                })

def add_expense(roll_no):
    load_expenses()
    title = input("Expense note: ").strip()
    if title == "":
        title = "Misc"
    while True:
        try:
            amount = float(input("Amount (Rs.): "))
            if amount < 0:
                print("Can't be negative.")
            else:
                break
        except ValueError:
            print("Enter a valid number.")
    expenses.setdefault(roll_no, []).append({"title": title, "amount": amount})
    save_expenses()
    print("Logged expense and saved to CSV.")

def calculate_total(roll_no):
    if roll_no not in expenses:
        load_expenses()
    if roll_no not in expenses:
        return 0
    total = 0
    for item in expenses[roll_no]:
        total = total + item["amount"]
    return total

def view_expenses(roll_no):
    load_expenses()
    if roll_no not in expenses or len(expenses[roll_no]) == 0:
        print("No expenses logged for this student yet.")
        return
    print("\n--- Expense List ---")
    print("Roll no:", roll_no)
    for item in expenses[roll_no]:
        print(f"- {item['title']}: Rs. {format(item['amount'], '.2f')}")
    print("Spent so far: Rs.", format(calculate_total(roll_no), ".2f"))

load_expenses()