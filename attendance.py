attendance = {}

def add_attendance(roll_no):
    while True:
        try:
            total_classes = int(input("Total classes held: "))
            if total_classes <= 0:
                print("Has to be above zero.")
            else:
                break
        except ValueError:
            print("Need a whole number here.")
    while True:
        try:
            attended = int(input("Classes attended: "))
            if attended < 0:
                print("Can't be negative.")
            elif attended > total_classes:
                print("Can't attend more classes than held.")
            else:
                break
        except ValueError:
            print("Need a whole number here.")
    attendance[roll_no] = {
        "total_classes": total_classes,
        "attended": attended
    }
    print("Saved attendance.")

def calculate_attendance(roll_no):
    if roll_no not in attendance:
        return 0
    total = attendance[roll_no]["total_classes"]
    attended = attendance[roll_no]["attended"]
    percentage = (attended / total) * 100
    return percentage

def check_attendance(roll_no):
    percentage = calculate_attendance(roll_no)
    print("\n--- Attendance Check ---")
    print("Roll no:", roll_no)
    print("Attendance:", format(percentage, ".2f"), "%")
    if percentage >= 75:
        print("Status: Eligible")
    elif percentage >= 65:
        print("Status: Warning")
    else:
        print("Status: Low")
    return percentage