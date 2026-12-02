import csv
import os

DATA_DIR = "data"
ATTENDANCE_CSV = os.path.join(DATA_DIR, "attendance.csv")
attendance = {}

def load_attendance():
    attendance.clear()
    if not os.path.exists(ATTENDANCE_CSV):
        return attendance
    with open(ATTENDANCE_CSV, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            roll_no = row["roll_no"].strip()
            attendance[roll_no] = {
                "total_classes": int(row["total_classes"]),
                "attended": int(row["attended"]),
            }
    return attendance

def save_attendance():
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(ATTENDANCE_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["roll_no", "total_classes", "attended", "percentage"])
        writer.writeheader()
        for roll_no, rec in attendance.items():
            pct = (rec["attended"] / rec["total_classes"]) * 100 if rec["total_classes"] > 0 else 0
            writer.writerow({
                "roll_no": roll_no,
                "total_classes": rec["total_classes"],
                "attended": rec["attended"],
                "percentage": round(pct, 2),
            })

def add_attendance(roll_no):
    load_attendance()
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
        "attended": attended,
    }
    save_attendance()
    print("Saved attendance to CSV.")

def calculate_attendance(roll_no):
    if roll_no not in attendance:
        load_attendance()
    if roll_no not in attendance:
        return 0
    total = attendance[roll_no]["total_classes"]
    attended = attendance[roll_no]["attended"]
    return (attended / total) * 100

def check_attendance(roll_no):
    load_attendance()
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

load_attendance()