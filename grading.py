grades = {}


def add_marks(roll_no):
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
                print("Saved marks.")
                break
            else:
                print("Each mark must be from 0 to 100.")
        except ValueError:
            print("Invalid input—use numbers only.")

def calculate_total(roll_no):
    if roll_no not in grades:
        return 0
    total = 0
    for mark in grades[roll_no]:
        total = total + mark
    return total

def calculate_average(roll_no):
    if roll_no not in grades:
        return 0
    total = calculate_total(roll_no)
    count = len(grades[roll_no])
    return total / count

def get_grade(roll_no):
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
    if roll_no not in grades:
        print("No marks recorded yet for this student.")
        return
    print("\n--- Grade Summary ---")
    print("Roll no:", roll_no)
    print("Total:", format(calculate_total(roll_no), ".2f"))
    print("Average:", format(calculate_average(roll_no), ".2f"))
    print("Grade:", get_grade(roll_no))