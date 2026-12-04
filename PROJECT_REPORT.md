# CSE101 Capstone Mini-Project Report
## Student Grade & Performance Analytics

**Student Name:** ____________________  
**Roll Number:** ____________________  
**Course:** Programming for Problem Solving Using Python (CSE101)  
**Project Idea:** 10 – Student Grade & Performance Analytics  
**Faculty:** ____________________  
**Date:** ____________________

---

## 1. Problem Statement
Educational institutions handle student marks and attendance across multiple subjects. Manually calculating averages, assigning grades, identifying toppers, and finding students who may need academic support can be time-consuming. This project provides a menu-driven Python application to store student academic records, calculate performance, and analyse patterns using data-analysis libraries.

## 2. Objectives
- Store student identity, programme type, marks, and attendance.
- Calculate total marks, average marks, and grades.
- Apply different grading schemes for undergraduate and postgraduate students.
- Rank students and identify at-risk students.
- Save and retrieve records using CSV and JSON.
- Clean and analyse records using Pandas and NumPy.
- Visualise performance using at least three charts.

## 3. Tools and Technologies
Python, VS Code, CSV, JSON, Pandas, NumPy, Matplotlib, and Seaborn.

## 4. Methodology
The user interacts with a menu in `main.py`. Student objects are created using classes in `models.py`. The `storage.py` module saves and loads records. The `analysis.py` module reads the CSV data, removes duplicate and incomplete records, filters and groups data, calculates statistics, generates charts, and writes an insights summary.

## 5. Flowchart
```text
START
  |
Load saved student records
  |
Display menu
  |
Get and validate user choice
  |
  +--> Add / Search / Display / Rank / Recursive demo
  |
  +--> Save records (CSV and JSON)
  |
  +--> Run analysis --> Clean data --> Statistics
  |                         |
  |                    Generate 3 charts
  |                         |
  |                    Save insights text
  |
  +--> Exit? -- No --> Display menu again
         |
        Yes
         |
        END
```

## 6. Class Design
- `Student`: stores common student information, validates values, calculates total and average, and provides a base grade method.
- `UGStudent`: inherits from `Student` and overrides the grading method.
- `PGStudent`: inherits from `Student` and overrides the grading method.
- `InvalidStudentDataError`: custom exception for invalid student information.

## 7. Unit-wise Concept Mapping
| Unit | Required concepts | Implementation |
|---|---|---|
| Unit 1 | Menu loop, conditions, break/continue, validation, casting, f-strings | `main.py` |
| Unit 2 | Functions, list, tuple, set, dictionary, recursion, list comprehension, sorting | `main.py`, `models.py` |
| Unit 3 | Classes, constructors, encapsulation, inheritance, polymorphism, CSV/JSON, custom exception, lambda | `models.py`, `storage.py`, `main.py` |
| Unit 4 | Pandas cleaning/filtering/grouping, NumPy statistics, 3 charts, insights file | `analysis.py` |

## 8. Data Analysis and Visualisations
The analysis creates:
1. Marks vs attendance scatter plot, including a correlation value.
2. Subject-wise marks box plot.
3. Top 10 students bar chart.

The generated `insights_summary.txt` records the valid student count, overall average, standard deviation, correlation, subject summary, top students, and at-risk students.

## 9. Results and Screenshots
Insert your own screenshots after running the project:
- Screenshot 1: VS Code project folder and files.
- Screenshot 2: Application menu.
- Screenshot 3: Student records displayed or added.
- Screenshot 4: Analysis output and insights summary.
- Screenshot 5: Marks vs attendance scatter plot.
- Screenshot 6: Subject-wise box plot.
- Screenshot 7: Top 10 students bar chart.

## 10. Conclusion
The project demonstrates how Python fundamentals, functions and data structures, object-oriented programming, file handling, and data-analysis libraries can be combined to solve a practical academic performance analysis problem. It can be extended with a graphical interface, database storage, or additional academic reports.

## 11. Future Scope
- Add a graphical user interface.
- Store records in a database.
- Add semester-wise comparison.
- Export individual student report cards.
- Add role-based access for faculty and students.
