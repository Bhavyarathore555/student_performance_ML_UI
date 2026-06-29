import pandas as pd
from ml.remarks import generate_remark


def analyze_student(roll_no):
    # Load dataset
    df = pd.read_csv("data/student_performance.csv")

    # Filter student records
    student = df[df["Roll_No"] == roll_no]

    if student.empty:
        print("Student not found!")
        return

    # Sort by year
    student = student.sort_values("Year")

    # Subjects
    subjects = ["Math", "Science", "English", "Hindi"]

    # Calculate subject averages
    averages = {}

    for subject in subjects:
        averages[subject] = round(student[subject].mean(), 2)

    # Strongest and weakest subjects
    strongest = max(averages, key=averages.get)
    weakest = min(averages, key=averages.get)

    # Overall average
    overall_avg = round(sum(averages.values()) / len(averages), 2)

    print("\n" + "=" * 60)
    print("STUDENT PERFORMANCE ANALYSIS")
    print("=" * 60)

    print(f"Name      : {student.iloc[0]['Name']}")
    print(f"Roll No   : {roll_no}")

    print("\nSUBJECT AVERAGES")
    print("-" * 40)

    for subject, avg in averages.items():
        print(f"{subject:<10}: {avg}")

    print("\nOVERALL SUMMARY")
    print("-" * 40)
    print(f"Overall Average   : {overall_avg}")
    print(f"Strongest Subject : {strongest}")
    print(f"Weakest Subject   : {weakest}")

    # =====================================
    # YEARLY PERFORMANCE ANALYSIS
    # =====================================

    print("\nYEARLY PERFORMANCE")
    print("-" * 40)

    yearly_average = []

    for _, row in student.iterrows():

        avg = round(
            (
                row["Math"]
                + row["Science"]
                + row["English"]
                + row["Hindi"]
            ) / 4,
            2
        )

        yearly_average.append(avg)

        print(f"{row['Year']} : {avg}")

    # =====================================
    # TREND ANALYSIS
    # =====================================

    first_year_avg = yearly_average[0]
    last_year_avg = yearly_average[-1]

    improvement_percentage = round(
        ((last_year_avg - first_year_avg) / first_year_avg) * 100,
        2
    )

    if improvement_percentage > 15:
        trend = "Excellent Growth 📈"

    elif improvement_percentage > 5:
        trend = "Moderate Growth 📈"

    elif improvement_percentage > 0:
        trend = "Slight Growth ↗"

    else:
        trend = "Needs Attention 📉"

    print("\nTREND ANALYSIS")
    print("-" * 40)
    print(f"Performance Trend : {trend}")

    print(
        f"The student's average performance has improved by "
        f"{improvement_percentage}% over the last 5 years."
    )

    # =====================================
    # AI REMARK GENERATION
    # =====================================

    remark = generate_remark(
        student.iloc[0]["Name"],
        strongest,
        weakest,
        improvement_percentage
    )

    print("\nAI GENERATED REMARK")
    print("-" * 40)
    print(remark)

    print("\n" + "=" * 60)