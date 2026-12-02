import csv
import os
from expenses import calculate_total

DATA_DIR = "data"
BILLS_CSV = os.path.join(DATA_DIR, "bills.csv")
bills = {}

def load_bills():
    bills.clear()
    if not os.path.exists(BILLS_CSV):
        return bills
    with open(BILLS_CSV, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            roll_no = row["roll_no"].strip()
            bills[roll_no] = {
                "expenses": float(row["expenses"]),
                "extra_charges": float(row["extra_charges"]),
                "discount": float(row["discount"]),
                "final_amount": float(row["final_amount"]),
            }
    return bills

def save_bills():
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(BILLS_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f, fieldnames=["roll_no", "expenses", "extra_charges", "discount", "final_amount"]
        )
        writer.writeheader()
        for roll_no, b in bills.items():
            writer.writerow({
                "roll_no": roll_no,
                "expenses": b["expenses"],
                "extra_charges": b["extra_charges"],
                "discount": b["discount"],
                "final_amount": b["final_amount"],
            })

def generate_bill(roll_no):
    load_bills()
    print("\n--- Make Bill ---")
    expense_amount = calculate_total(roll_no)
    print("Current expenses: Rs.", format(expense_amount, ".2f"))
    while True:
        try:
            extra_charges = float(input("Extra charges: "))
            if extra_charges < 0:
                print("Charges can't be negative.")
            else:
                break
        except ValueError:
            print("Enter a valid amount.")
    total_amount = expense_amount + extra_charges
    while True:
        try:
            discount = float(input("Discount: "))
            if discount < 0:
                print("Discount can't be negative.")
            elif discount > total_amount:
                print("Discount is bigger than the total.")
            else:
                break
        except ValueError:
            print("Enter a valid amount.")
    final_amount = total_amount - discount
    bills[roll_no] = {
        "expenses": expense_amount,
        "extra_charges": extra_charges,
        "discount": discount,
        "final_amount": final_amount,
    }
    save_bills()
    print("\n*** Bill Summary ***")
    print("Roll no:", roll_no)
    print("Expenses: Rs.", format(expense_amount, ".2f"))
    print("Extra: Rs.", format(extra_charges, ".2f"))
    print("Discount: Rs.", format(discount, ".2f"))
    print("Payable: Rs.", format(final_amount, ".2f"))
    print("********************")
    print("Bill saved to CSV.")

def view_bill(roll_no):
    load_bills()
    if roll_no not in bills:
        print("No bill made for this student yet.")
        return
    bill = bills[roll_no]
    print("\n--- Saved Bill ---")
    print("Roll no:", roll_no)
    print("Expenses: Rs.", format(bill["expenses"], ".2f"))
    print("Extra: Rs.", format(bill["extra_charges"], ".2f"))
    print("Discount: Rs.", format(bill["discount"], ".2f"))
    print("Payable: Rs.", format(bill["final_amount"], ".2f"))

load_bills()