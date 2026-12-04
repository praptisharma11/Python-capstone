import csv
import json
import random
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)
subjects = ["Python", "Mathematics", "Computer Fundamentals", "English"]
random.seed(101)
rows = []

first_names = ["Aarav", "Ananya", "Ishita", "Rohan", "Meera", "Kabir", "Diya",
               "Arjun", "Sana", "Vivaan", "Aditi", "Reyansh", "Kavya", "Ishaan"]
last_names = ["Sharma", "Verma", "Singh", "Gupta", "Mehta", "Khan", "Rao"]

for number in range(1, 101):
    marks = {subject: random.randint(32, 100) for subject in subjects}
    rows.append({
        "roll_no": f"CSE{number:03d}",
        "name": f"{random.choice(first_names)} {random.choice(last_names)}",
        "student_type": "UG" if number % 4 else "PG",
        "attendance": random.randint(55, 100),
        "subject_marks": marks,
        "total": sum(marks.values()),
        "average": round(sum(marks.values()) / len(marks), 2),
        "grade": "A" if sum(marks.values()) / 4 >= 85 else
                 "B" if sum(marks.values()) / 4 >= 70 else
                 "C" if sum(marks.values()) / 4 >= 55 else
                 "D" if sum(marks.values()) / 4 >= 40 else "F"
    })

csv_path = DATA_DIR / "students.csv"
with open(csv_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=rows[0].keys())
    writer.writeheader()
    for row in rows:
        output_row = row.copy()
        output_row["subject_marks"] = json.dumps(row["subject_marks"])
        writer.writerow(output_row)

with open(DATA_DIR / "students.json", "w", encoding="utf-8") as file:
    json.dump(rows, file, indent=4)

print(f"Generated {len(rows)} sample student records.")
print(f"CSV: {csv_path}")
print(f"JSON: {DATA_DIR / 'students.json'}")

