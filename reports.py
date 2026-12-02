from attendance import attendance, calculate_attendance
from grading import grades, calculate_average, get_grade
from expenses import calculate_total
from billing import bills

def student_report(roll_no):
    print("\n--- Student Overview ---")
    print("Roll no:", roll_no)

    if roll_no in attendance:
        percentage = calculate_attendance(roll_no)
        print("Attendance:", format(percentage, ".2f"), "%")

        if percentage >= 75:
            print("Status: Eligible")
        elif percentage >= 65:
            print("Status: Warning")
        else:
            print("Status: Low attendance")
    else:
        print("Attendance: No record yet")

    if roll_no in grades:
        print("Avg marks:", format(calculate_average(roll_no), ".2f"))
        print("Grade:", get_grade(roll_no))
    else:
        print("Marks: No record yet")

    print("Expenses: Rs.", format(calculate_total(roll_no), ".2f"))

    if roll_no in bills:
        print("Bill total: Rs.", format(bills[roll_no]["final_amount"], ".2f"))
    else:
        print("Bill: Not made yet")

    print("------------------------")

def attendance_summary():
    eligible = 0
    warning = 0
    shortage = 0

    for roll_no in attendance:
        percentage = calculate_attendance(roll_no)

        if percentage >= 75:
            eligible = eligible + 1
        elif percentage >= 65:
            warning = warning + 1
        else:
            shortage = shortage + 1

    print("\n*** Attendance Breakdown ***")
    print("Eligible:", eligible)
    print("Warning:", warning)
    print("Low:", shortage)
    print("Counted:", eligible + warning + shortage)
    print("****************************")