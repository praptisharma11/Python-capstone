# Student Grade & Performance Analytics

**CSE101 Capstone Mini-Project – Project Idea 10**

## Overview
A menu-driven Python application to manage student marks and attendance, calculate grades, rank students, identify at-risk students, and analyse academic performance.

## Requirements
- Python 3.9+
- pandas
- numpy
- matplotlib
- seaborn

Install dependencies:
```bash
pip install -r requirements.txt
```

## Run the project
1. Open this folder in VS Code.
2. Run `python generate_data.py` to create 100 sample records in CSV and JSON.
3. Run `python main.py` to open the menu.
4. Choose option 6 to save data or option 7 to analyse data and create charts.

## Project files
- `models.py`: Student, UGStudent, PGStudent, custom exception, recursive average.
- `storage.py`: CSV and JSON loading/saving.
- `analysis.py`: Pandas cleaning, grouping, NumPy statistics, charts and insights.
- `main.py`: menu-driven application and input validation.
- `generate_data.py`: creates 100 sample records.
- `data/`: sample datasets.
- `outputs/`: generated charts and analysis files.

## Unit-wise concept mapping
| Unit | Concepts | Where used |
|---|---|---|
| 1 | while, if-elif, break, continue, input validation, type casting, f-strings | `main.py` |
| 2 | functions, list, tuple, set, dictionary, recursion, list comprehension, sorting | `main.py`, `models.py` |
| 3 | classes, constructors, encapsulation, inheritance, polymorphism, CSV/JSON, exception, lambda | `models.py`, `storage.py`, `main.py` |
| 4 | Pandas cleaning/filtering/grouping, NumPy statistics, 3 charts, insights text file | `analysis.py` |

## Charts
1. Marks vs attendance scatter plot.
2. Subject-wise marks box plot.
3. Top 10 students bar chart.

## Notes
The included records are synthetic sample data for demonstration. Replace them with approved project data if your instructor requires real records. Do not include private student information without permission.
