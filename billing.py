from expenses import calculate_total

bills = {}

def generate_bill(roll_no):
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
        "final_amount": final_amount
    }
    print("\n*** Bill Summary ***")
    print("Roll no:", roll_no)
    print("Expenses: Rs.", format(expense_amount, ".2f"))
    print("Extra: Rs.", format(extra_charges, ".2f"))
    print("Discount: Rs.", format(discount, ".2f"))
    print("Payable: Rs.", format(final_amount, ".2f"))
    print("********************")
    print("Bill saved.")

def view_bill(roll_no):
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