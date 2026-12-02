import csv
import os
from attendance import attendance, calculate_attendance, load_attendance
from grading import grades, calculate_average, get_grade, load_grades
from expenses import calculate_total, load_expenses
from billing import bills, load_bills

REPORTS_DIR = "reports"
STUDENT_REPORT_CSV = os.path.join(REPORTS_DIR, "student_reports.csv")
ATTENDANCE_SUMMARY_CSV = os.path.join(REPORTS_DIR, "attendance_summary.csv")

def _write_student_report_csv(row_data):
    os.makedirs(REPORTS_DIR, exist_ok=True)
    existing = {}
    if os.path.exists(STUDENT_REPORT_CSV):
        with open(STUDENT_REPORT_CSV, "r", newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                existing[r["roll_no"]] = r
    existing[row_data["roll_no"]] = row_data
    fieldnames = [
        "roll_no", "attendance_pct", "attendance_status",
        "avg_marks", "grade", "expenses", "final_bill"
    ]
    with open(STUDENT_REPORT_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for r in existing.values():
            writer.writerow(r)

def student_report(roll_no):
    load_attendance()
    load_grades()
    load_expenses()
    load_bills()

    print("\n--- Student Overview ---")
    print("Roll no:", roll_no)

    if roll_no in attendance:
        percentage = calculate_attendance(roll_no)
        print("Attendance:", format(percentage, ".2f"), "%")
        if percentage >= 75:
            att_status = "Eligible"
        elif percentage >= 65:
            att_status = "Warning"
        else:
            att_status = "Low attendance"
        print("Status:", att_status)
        att_pct_str = format(percentage, ".2f")
    else:
        print("Attendance: No record yet")
        att_pct_str = "N/A"
        att_status = "No record yet"

    if roll_no in grades:
        avg_marks = calculate_average(roll_no)
        grade_val = get_grade(roll_no)
        print("Avg marks:", format(avg_marks, ".2f"))
        print("Grade:", grade_val)
        avg_str = format(avg_marks, ".2f")
    else:
        print("Marks: No record yet")
        avg_str = "N/A"
        grade_val = "No record yet"

    exp_total = calculate_total(roll_no)
    print("Expenses: Rs.", format(exp_total, ".2f"))

    if roll_no in bills:
        bill_val = format(bills[roll_no]["final_amount"], ".2f")
        print("Bill total: Rs.", bill_val)
    else:
        print("Bill: Not made yet")
        bill_val = "Not made yet"

    print("------------------------")

    _write_student_report_csv({
        "roll_no": str(roll_no),
        "attendance_pct": att_pct_str,
        "attendance_status": att_status,
        "avg_marks": avg_str,
        "grade": grade_val,
        "expenses": format(exp_total, ".2f"),
        "final_bill": bill_val,
    })
    print(f"Saved report to {STUDENT_REPORT_CSV}")

def attendance_summary():
    load_attendance()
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

    total_counted = eligible + warning + shortage
    print("\n*** Attendance Breakdown ***")
    print("Eligible:", eligible)
    print("Warning:", warning)
    print("Low:", shortage)
    print("Counted:", total_counted)
    print("****************************")

    os.makedirs(REPORTS_DIR, exist_ok=True)
    with open(ATTENDANCE_SUMMARY_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["eligible", "warning", "low", "counted"])
        writer.writeheader()
        writer.writerow({
            "eligible": eligible,
            "warning": warning,
            "low": shortage,
            "counted": total_counted,
        })
    print(f"Saved summary to {ATTENDANCE_SUMMARY_CSV}")