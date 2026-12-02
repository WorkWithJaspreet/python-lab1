from validators import integer_validator, string_validator
from expenses import add_expense, view_expenses
from attendance import add_attendance, check_attendance
from grading import add_marks, view_result
from billing import generate_bill
from reports import student_report, attendance_summary

students = {}

def register_student():
    print("\n--- New Student ---")
    roll_no = string_validator("Roll number: ")
    if roll_no in students:
        print("That roll number is already in use.")
        return
    name = string_validator("Student name: ")
    students[roll_no] = {"name": name}
    print("Added student to records.")

def check_student():
    roll_no = string_validator("Roll number: ")
    if roll_no not in students:
        print("No record found for that roll number. Register the student first.")
        return None
    print("Found:", students[roll_no]["name"])
    return roll_no

def main():
    while True:
        print("\n*** Student Records Menu ***")
        print("1. Register a student")
        print("2. Log expenses")
        print("3. See expenses")
        print("4. Mark attendance")
        print("5. View attendance")
        print("6. Enter marks")
        print("7. Check result")
        print("8. Make bill")
        print("9. Full student report")
        print("10. Overall attendance")
        print("11. Quit")
        print("****************************")
        choice = integer_validator("Pick an option (1-11): ", 1, 11)
        if choice == 1:
            register_student()
        elif choice == 2:
            roll_no = check_student()
            if roll_no is not None:
                add_expense(roll_no)
        elif choice == 3:
            roll_no = check_student()
            if roll_no is not None:
                view_expenses(roll_no)
        elif choice == 4:
            roll_no = check_student()
            if roll_no is not None:
                add_attendance(roll_no)
        elif choice == 5:
            roll_no = check_student()
            if roll_no is not None:
                check_attendance(roll_no)
        elif choice == 6:
            roll_no = check_student()
            if roll_no is not None:
                add_marks(roll_no)
        elif choice == 7:
            roll_no = check_student()
            if roll_no is not None:
                view_result(roll_no)
        elif choice == 8:
            roll_no = check_student()
            if roll_no is not None:
                generate_bill(roll_no)
        elif choice == 9:
            roll_no = check_student()
            if roll_no is not None:
                student_report(roll_no)
        elif choice == 10:
            attendance_summary()
        elif choice == 11:
            print("\nExiting... bye!")
            break

main()
