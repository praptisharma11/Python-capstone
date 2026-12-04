from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from storage import CSV_PATH

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"

def run_analysis(csv_path=CSV_PATH):
    OUTPUT_DIR.mkdir(exist_ok=True)
    df = pd.read_csv(csv_path)

    # Convert numeric columns and clean missing values.
    numeric_columns = ["attendance", "total", "average"]
    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")
    df = df.drop_duplicates(subset=["roll_no"])
    df = df.dropna(subset=["roll_no", "name", "attendance", "average"])
    df["attendance"] = df["attendance"].clip(0, 100)
    df["average"] = df["average"].clip(0, 100)

    # Parse subject marks and create a long-form subject table.
    df["subject_marks"] = df["subject_marks"].apply(
        lambda value: __import__("json").loads(value) if isinstance(value, str) else value
    )
    subject_rows = []
    for _, row in df.iterrows():
        for subject, mark in row["subject_marks"].items():
            subject_rows.append({"roll_no": row["roll_no"], "name": row["name"],
                                 "subject": subject, "marks": float(mark)})
    subject_df = pd.DataFrame(subject_rows)

    # Filtering and grouping with Pandas.
    toppers = df.sort_values("average", ascending=False).head(10)
    at_risk = df[(df["average"] < 50) | (df["attendance"] < 75)]
    subject_summary = subject_df.groupby("subject")["marks"].agg(
        ["mean", "min", "max"]
    ).round(2)

    # NumPy statistics and correlation.
    averages = df["average"].to_numpy(dtype=float)
    mean_average = float(np.mean(averages)) if len(averages) else 0.0
    std_average = float(np.std(averages)) if len(averages) else 0.0
    correlation = float(np.corrcoef(df["average"], df["attendance"])[0, 1]) \
        if len(df) > 1 and df["average"].nunique() > 1 and df["attendance"].nunique() > 1 else 0.0

    # Chart 1: Marks vs attendance scatter plot.
    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=df, x="attendance", y="average", hue="student_type")
    plt.title("Marks vs Attendance")
    plt.xlabel("Attendance (%)")
    plt.ylabel("Average Marks (%)")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "marks_vs_attendance.png", dpi=150)
    plt.close()

    # Chart 2: Subject-wise box plot.
    plt.figure(figsize=(9, 5))
    sns.boxplot(data=subject_df, x="subject", y="marks")
    plt.title("Subject-wise Marks Distribution")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "subject_wise_boxplot.png", dpi=150)
    plt.close()

    # Chart 3: Top 10 students bar chart.
    plt.figure(figsize=(9, 5))
    plt.bar(toppers["name"], toppers["average"])
    plt.title("Top 10 Students by Average Marks")
    plt.xticks(rotation=35, ha="right")
    plt.ylabel("Average Marks (%)")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "top_10_students.png", dpi=150)
    plt.close()

    # Save cleaned dataset and insights summary.
    clean_df = df.drop(columns=["subject_marks"])
    clean_df.to_csv(OUTPUT_DIR / "cleaned_students.csv", index=False)
    subject_summary.to_csv(OUTPUT_DIR / "subject_summary.csv")

    with open(OUTPUT_DIR / "insights_summary.txt", "w", encoding="utf-8") as file:
        file.write("STUDENT GRADE & PERFORMANCE ANALYTICS - INSIGHTS\n")
        file.write("=" * 55 + "\n")
        file.write(f"Number of valid unique students: {len(df)}\n")
        file.write(f"Overall average marks: {mean_average:.2f}%\n")
        file.write(f"Standard deviation of averages: {std_average:.2f}\n")
        file.write(f"Correlation (attendance and average marks): {correlation:.3f}\n")
        file.write(f"Students in at-risk list: {len(at_risk)}\n\n")
        file.write("Subject-wise mean marks:\n")
        file.write(subject_summary.to_string())
        file.write("\n\nTop 10 students:\n")
        file.write(toppers[["roll_no", "name", "average", "grade"]].to_string(index=False))
        file.write("\n\nAt-risk students:\n")
        file.write(at_risk[["roll_no", "name", "average", "attendance"]].to_string(index=False))
        file.write("\n")

    print("\n--- DATA ANALYSIS ---")
    print(f"Valid students: {len(df)}")
    print(f"Overall average: {mean_average:.2f}%")
    print(f"Attendance/marks correlation: {correlation:.3f}")
    print("\nSubject-wise summary:\n", subject_summary)
    print("\nTop students:\n", toppers[["roll_no", "name", "average", "grade"]].to_string(index=False))
    print("\nAt-risk students:\n", at_risk[["roll_no", "name", "average", "attendance"]].to_string(index=False))
    print(f"\nCharts and reports saved in: {OUTPUT_DIR}")
    return df
