# ==================================================
# STUDENT GRADE ASSESSMENT SYSTEM
# Features: Manual Entry | Import TXT / CSV | Generate Report
# ==================================================
import csv
from collections import defaultdict

# --------------------------
# SYSTEM DATA
# --------------------------
# Predefined subjects and their assessments
subjects_assessments = {
    "Math": ["Quiz 1", "Quiz 2", "Midterm Exam", "Final Exam"],
    "Science": ["Quiz 1", "Lab Activity", "Midterm Exam", "Final Exam"],
    "English": ["Oral Recitation", "Written Exam", "Final Exam"],
    "History": ["Quiz 1", "Research Project", "Final Exam"]
}
# Registered students
students = {
    "S001": "Juan Dela Cruz",
    "S002": "Maria Santos",
    "S003": "Jose Reyes",
    "S004": "Ana Garcia"
}
# Storage: {student_id: {subject: {assessment: grade}}}
grade_records = defaultdict(lambda: defaultdict(dict))


# --------------------------
# VALIDATION FUNCTION
# --------------------------
def is_valid_input(student_id, subject, assessment, grade):
    """Check if all data is valid"""
    if student_id not in students:
        return False, "Invalid Student ID"
    if subject not in subjects_assessments:
        return False, "Invalid Subject"
    if assessment not in subjects_assessments[subject]:
        return False, "Invalid Assessment for this subject"
    try:
        grade_val = float(grade)
        if not (0 <= grade_val <= 100):
            return False, "Grade must be between 0-100"
    except ValueError:
        return False, "Grade must be a number"
    return True, "Valid"


# --------------------------
# FEATURE 1: MANUAL GRADE ENTRY
# --------------------------
def manual_entry():
    print("\n===== MANUAL GRADE ENTRY =====")

    # Select Subject
    print("\nAvailable Subjects:")
    for s in subjects_assessments.keys():
        print(f" - {s}")
    subject = input("Enter Subject: ").strip()
    if subject not in subjects_assessments:
        print("❌ Invalid Subject!")
        return
    # Select Assessment
    print(f"\nAssessments for {subject}:")
    for a in subjects_assessments[subject]:
        print(f" - {a}")
    assessment = input("Enter Assessment: ").strip()
    if assessment not in subjects_assessments[subject]:
        print("❌ Invalid Assessment!")
        return
    # Enter Student & Grade
    while True:
        student_id = input("\nEnter Student ID: ").strip()
        grade_input = input("Enter Grade (0-100): ").strip()
        valid, msg = is_valid_input(student_id, subject, assessment, grade_input)
        if valid:
            grade = float(grade_input)
            grade_records[student_id][subject][assessment] = grade
            print(f"✅ Saved: {students[student_id]} | {subject} | {assessment} = {grade:.2f}")
        else:
            print(f"❌ {msg}")
        more = input("\nRecord another? (Yes/No): ").strip().lower()
        if more != "yes":
            print("✅ Manual entry finished.")
            break


# --------------------------
# FEATURE 2: IMPORT FROM CSV FILE
# --------------------------
def import_from_csv():
    print("\n===== IMPORT GRADES FROM CSV =====")
    file_path = input("Enter CSV file path (e.g. grades.csv): ").strip()
    try:
        with open(file_path, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            success = 0
            errors = 0
            for row_num, row in enumerate(reader, 2):
                student_id = row.get("student_id", "").strip()
                subject = row.get("subject", "").strip()
                assessment = row.get("assessment", "").strip()
                grade = row.get("grade", "").strip()
                valid, msg = is_valid_input(student_id, subject, assessment, grade)
                if valid:
                    grade_records[student_id][subject][assessment] = float(grade)
                    success += 1
                else:
                    print(f"⚠️ Row {row_num}: {msg} — skipped")
                    errors += 1
            print(f"\n✅ Import Complete: {success} saved | {errors} skipped")
    except FileNotFoundError:
        print("❌ Error: File not found!")
    except Exception as e:
        print(f"❌ Error reading file: {e}")


# --------------------------
# FEATURE 3: IMPORT FROM TEXT FILE
# --------------------------
def import_from_text():
    print("\n===== IMPORT GRADES FROM TEXT FILE =====")
    print("📄 File format per line: student_id,subject,assessment,grade")
    file_path = input("Enter TXT file path (e.g. grades.txt): ").strip()
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
            success = 0
            errors = 0
            for line_num, line in enumerate(lines, 1):
                line = line.strip()
                if not line or line.startswith("#"):
                    continue  # skip empty/comments
                parts = [p.strip() for p in line.split(",")]
                if len(parts) != 4:
                    print(f"⚠️ Line {line_num}: Wrong format — skipped")
                    errors += 1
                    continue
                student_id, subject, assessment, grade = parts
                valid, msg = is_valid_input(student_id, subject, assessment, grade)
                if valid:
                    grade_records[student_id][subject][assessment] = float(grade)
                    success += 1
                else:
                    print(f"⚠️ Line {line_num}: {msg} — skipped")
                    errors += 1
            print(f"\n✅ Import Complete: {success} saved | {errors} skipped")
    except FileNotFoundError:
        print("❌ Error: File not found!")
    except Exception as e:
        print(f"❌ Error reading file: {e}")


# --------------------------
# FEATURE 4: GENERATE GRADE REPORT
# --------------------------
def generate_report():
    print("\n" + "=" * 70)
    print("📋                STUDENT GRADE REPORT                ")
    print("=" * 70)
    if not grade_records:
        print("📭 No grade records found. Please add or import grades first.")
        print("=" * 70)
        return
    # Option: report per student or all
    choice = input("Generate report for (1) Specific Student or (2) All Students? : ").strip()
    if choice == "1":
        student_id = input("Enter Student ID: ").strip()
        if student_id not in students:
            print("❌ Student not found!")
            return
        generate_student_report(student_id)
    else:
        for sid in students.keys():
            if sid in grade_records:
                generate_student_report(sid)
                print("-" * 70)


def generate_student_report(student_id):
    """Generate full report for ONE student"""
    student_name = students[student_id]
    print(f"\n👤 STUDENT: {student_name} ({student_id})")
    print("-" * 70)
    print(f"{'SUBJECT':<12} | {'ASSESSMENT':<18} | {'GRADE':<6} | {'REMARKS':<10}")
    print("-" * 70)
    total_subjects = 0
    total_final_grade = 0
    # Loop per subject
    for subject, assessments in subjects_assessments.items():
        if subject not in grade_records[student_id]:
            continue
        grades_in_subject = []
        # Show each assessment
        for asm in assessments:
            if asm in grade_records[student_id][subject]:
                g = grade_records[student_id][subject][asm]
                remarks = "PASSED" if g >= 75 else "FAILED"
                print(f"{subject:<12} | {asm:<18} | {g:<6.2f} | {remarks:<10}")
                grades_in_subject.append(g)
        # Subject Average
        if grades_in_subject:
            subj_avg = sum(grades_in_subject) / len(grades_in_subject)
            subj_remarks = "PASSED" if subj_avg >= 75 else "FAILED"
            print(f"{'→ AVERAGE':<12} | {'':<18} | {subj_avg:<6.2f} | {subj_remarks:<10}")
            total_subjects += 1
            total_final_grade += subj_avg
            print("-" * 70)
    # OVERALL RESULT
    if total_subjects > 0:
        overall_avg = total_final_grade / total_subjects
        final_remarks = "✅ OVERALL PASSED" if overall_avg >= 75 else "❌ OVERALL FAILED"
        print(f"🎓 FINAL GENERAL AVERAGE: {overall_avg:.2f}")
        print(f"📌 FINAL REMARKS: {final_remarks}")
    else:
        print("📌 No grades recorded for this student.")


# --------------------------
# MAIN MENU
# --------------------------
def main():
    # ✅ SAMPLE DATA — so you SEE RESULT RIGHT AWAY
    print("ℹ️  [SYSTEM] Sample grades preloaded. You can generate report immediately!")
    grade_records["S001"]["Math"]["Quiz 1"] = 88
    grade_records["S001"]["Math"]["Quiz 2"] = 91
    grade_records["S001"]["Math"]["Midterm Exam"] = 94
    grade_records["S001"]["Science"]["Quiz 1"] = 85
    grade_records["S001"]["Science"]["Final Exam"] = 87
    grade_records["S002"]["Math"]["Quiz 1"] = 72
    grade_records["S002"]["Math"]["Final Exam"] = 78
    while True:
        print("\n" + "=" * 50)
        print("📘 STUDENT GRADE ASSESSMENT SYSTEM")
        print("=" * 50)
        print("1. Record Grade (Manual Entry)")
        print("2. Import Grades from CSV File")
        print("3. Import Grades from Text File")
        print("4. Generate Grade Report")
        print("5. Exit")
        print("-" * 50)
        option = input("Enter your choice (1-5): ").strip()
        if option == "1":
            manual_entry()
        elif option == "2":
            import_from_csv()
        elif option == "3":
            import_from_text()
        elif option == "4":
            generate_report()
        elif option == "5":
            print("👋 Program closed. Goodbye!")
            break
        else:
            print("❌ Invalid choice! Enter 1–5.")


# --------------------------
# RUN SYSTEM
# --------------------------
if __name__ == "_main_":
    main()
