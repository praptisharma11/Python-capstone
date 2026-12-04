from models import UGStudent, PGStudent, InvalidStudentDataError, recursive_average
from storage import (save_students_csv, save_students_json,
                     load_students_csv, load_students_json)
from analysis import run_analysis

# Tuple: fixed list of subjects.
SUBJECTS = ("Python", "Mathematics", "Computer Fundamentals", "English")
# Set: used for fast duplicate roll-number detection.
used_roll_numbers = set()

def get_number(prompt, minimum, maximum):
    while True:
        try:
            value = float(input(prompt))
            if minimum <= value <= maximum:
                return value
            print(f"Enter a value between {minimum} and {maximum}.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def add_student(students):
    print("\n--- ADD STUDENT ---")
    roll_no = input("Enter roll number: ").strip()
    if roll_no in {s.roll_no for s in students}:
        print("This roll number already exists.")
        return
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    student_type = input("Enter student type (UG/PG): ").strip().upper()
    if student_type not in ("UG", "PG"):
        print("Please enter UG or PG.")
        return
    attendance = get_number("Enter attendance percentage: ", 0, 100)
    marks = {}
    for subject in SUBJECTS:
        marks[subject] = get_number(f"Enter marks in {subject} (0-100): ", 0, 100)
    try:
        cls = PGStudent if student_type == "PG" else UGStudent
        students.append(cls(roll_no, name, attendance, marks))
        print("Student added successfully.")
    except InvalidStudentDataError as error:
        print(f"Could not add student: {error}")

def display_students(students):
    if not students:
        print("No student records available.")
        return
    print("\n{:<12} {:<22} {:<8} {:<12} {:<8}".format(
        "Roll No", "Name", "Type", "Average", "Grade"))
    print("-" * 66)
    for student in students:
        print(f"{student.roll_no:<12} {student.name:<22} "
              f"{student.category():<8} {student.average_marks():<12.2f} "
              f"{student.grade():<8}")

def search_student(students):
    roll_no = input("Enter roll number to search: ").strip()
    matches = [s for s in students if s.roll_no == roll_no]  # list comprehension
    if matches:
        print(matches[0].to_dict())
    else:
        print("Student not found.")

def show_recursive_demo():
    nested_marks = [[80, 90], (70, 85), [95]]
    print("Nested marks:", nested_marks)
    print(f"Recursive average: {recursive_average(nested_marks):.2f}")

def show_sorted_students(students):
    # lambda is used as a sort key.
    ordered = sorted(students, key=lambda student: student.average_marks(), reverse=True)
    print("\n--- STUDENTS RANKED BY AVERAGE ---")
    for rank, student in enumerate(ordered, start=1):
        print(f"{rank}. {student.name} - {student.average_marks():.2f}%")

def main():
    students = load_students_csv()
    if not students:
        students = load_students_json()
    print(f"Loaded {len(students)} student records.")

    while True:  # menu-driven main loop
        print("\n========== STUDENT GRADE & PERFORMANCE ANALYTICS ==========")
        print("1. Add student")
        print("2. Display all students")
        print("3. Search student")
        print("4. Rank students")
        print("5. Recursive average demonstration")
        print("6. Save records (CSV and JSON)")
        print("7. Run data analysis and generate charts")
        print("8. Exit")
        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            show_sorted_students(students)
        elif choice == "5":
            show_recursive_demo()
        elif choice == "6":
            save_students_csv(students)
            save_students_json(students)
            print("Records saved to data/students.csv and data/students.json.")
        elif choice == "7":
            save_students_csv(students)
            run_analysis()
        elif choice == "8":
            save_students_csv(students)
            save_students_json(students)
            print("Thank you for using the application!")
            break
        else:
            print("Invalid menu choice. Please select 1-8.")
            continue

if __name__ == "__main__":
    main()
