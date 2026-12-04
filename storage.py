import csv
import json
from pathlib import Path
from models import UGStudent, PGStudent, InvalidStudentDataError

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
CSV_PATH = DATA_DIR / "students.csv"
JSON_PATH = DATA_DIR / "students.json"

def save_students_csv(students, path=CSV_PATH):
    DATA_DIR.mkdir(exist_ok=True)
    fields = ["roll_no", "name", "student_type", "attendance",
              "subject_marks", "total", "average", "grade"]
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        for student in students:
            row = student.to_dict()
            row["subject_marks"] = json.dumps(row["subject_marks"])
            writer.writerow(row)

def save_students_json(students, path=JSON_PATH):
    DATA_DIR.mkdir(exist_ok=True)
    with open(path, "w", encoding="utf-8") as file:
        json.dump([s.to_dict() for s in students], file, indent=4)

def load_students_csv(path=CSV_PATH):
    students = []
    if not Path(path).exists():
        return students
    with open(path, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            try:
                marks = json.loads(row["subject_marks"])
                cls = PGStudent if row["student_type"] == "PG" else UGStudent
                students.append(cls(row["roll_no"], row["name"],
                                    row["attendance"], marks))
            except (ValueError, KeyError, json.JSONDecodeError, InvalidStudentDataError) as error:
                print(f"Skipping invalid CSV row: {error}")
    return students

def load_students_json(path=JSON_PATH):
    if not Path(path).exists():
        return []
    with open(path, encoding="utf-8") as file:
        rows = json.load(file)
    students = []
    for row in rows:
        cls = PGStudent if row.get("student_type") == "PG" else UGStudent
        students.append(cls(row["roll_no"], row["name"],
                            row["attendance"], row["subject_marks"]))
    return students
