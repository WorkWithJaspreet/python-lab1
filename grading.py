import csv
import os

DATA_DIR = "data"
GRADES_CSV = os.path.join(DATA_DIR, "grades.csv")
grades = {}

def load_grades():
    grades.clear()
    if not os.path.exists(GRADES_CSV):
        return grades
    with open(GRADES_CSV, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            roll_no = row["roll_no"].strip()
            raw_marks = row["marks"].strip()
            if raw_marks:
                grades[roll_no] = [float(x) for x in raw_marks.split("|")]
    return grades

def save_grades():
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(GRADES_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["roll_no", "marks", "total", "average", "grade"])
        writer.writeheader()
        for roll_no, mark_list in grades.items():
            total = sum(mark_list)
            avg = total / len(mark_list) if mark_list else 0
            writer.writerow({
                "roll_no": roll_no,
                "marks": "|".join(str(m) for m in mark_list),
                "total": round(total, 2),
                "average": round(avg, 2),
                "grade": get_grade(roll_no),
            })

def add_marks(roll_no):
    load_grades()
    while True:
        try:
            marks = input("Marks (comma-separated): ").strip()
            if marks == "":
                print("Nothing entered—type at least one mark.")
                continue
            mark_list = list(map(float, marks.split(",")))
            valid = True
            for mark in mark_list:
                if mark < 0 or mark > 100:
                    valid = False
                    break
            if valid:
                grades[roll_no] = mark_list
                save_grades()
                print("Saved marks to CSV.")
                break
            else:
                print("Each mark must be from 0 to 100.")
        except ValueError:
            print("Invalid input—use numbers only.")

def calculate_total(roll_no):
    if roll_no not in grades:
        load_grades()
    if roll_no not in grades:
        return 0
    total = 0
    for mark in grades[roll_no]:
        total = total + mark
    return total

def calculate_average(roll_no):
    if roll_no not in grades:
        load_grades()
    if roll_no not in grades:
        return 0
    total = calculate_total(roll_no)
    count = len(grades[roll_no])
    return total / count

def get_grade(roll_no):
    if isinstance(roll_no, (int, float)):
        average = float(roll_no)
    else:
        if roll_no not in grades:
            load_grades()
        if roll_no not in grades:
            return "No Result"
        average = calculate_average(roll_no)
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "Fail"

def view_result(roll_no):
    load_grades()
    if roll_no not in grades:
        print("No marks recorded yet for this student.")
        return
    print("\n--- Grade Summary ---")
    print("Roll no:", roll_no)
    print("Total:", format(calculate_total(roll_no), ".2f"))
    print("Average:", format(calculate_average(roll_no), ".2f"))
    print("Grade:", get_grade(roll_no))

load_grades()