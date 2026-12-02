expenses = {}

def add_expense(roll_no):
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
    if roll_no not in expenses:
        expenses[roll_no] = []
    expenses[roll_no].append({"title": title, "amount": amount})
    print("Logged expense.")

def calculate_total(roll_no):
    if roll_no not in expenses:
        return 0
    total = 0
    for item in expenses[roll_no]:
        total = total + item["amount"]
    return total

def view_expenses(roll_no):
    if roll_no not in expenses or len(expenses[roll_no]) == 0:
        print("No expenses logged for this student yet.")
        return
    print("\n--- Expense List ---")
    print("Roll no:", roll_no)
    for item in expenses[roll_no]:
        print(f"- {item['title']}: Rs. {format(item['amount'], '.2f')}")
    print("Spent so far: Rs.", format(calculate_total(roll_no), ".2f"))