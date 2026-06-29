from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# Load Dataset
df = pd.read_csv("data/student_performance.csv")


@app.route("/")
def login():
    return render_template("login.html")


@app.route("/dashboard", methods=["POST"])
def dashboard():

    roll_no = request.form["roll_no"].strip()

    # Get student records
    student_records = df[df["Roll_No"] == roll_no]

    if student_records.empty:
        return f"Student with Roll Number '{roll_no}' not found."

    # Sort by year
    student_records = student_records.sort_values("Year")

    # Current year record
    latest_record = student_records.iloc[-1]

    # ==========================
    # Graph Data
    # ==========================

    years = [int(year) for year in student_records["Year"]]

    performance = []

    for _, row in student_records.iterrows():

        avg = round(
            (
                row["Math"]
                + row["Science"]
                + row["English"]
                + row["Hindi"]
            ) / 4,
            2
        )

        performance.append(float(avg))

    # ==========================
    # Subject Analysis
    # ==========================

    subjects = ["Math", "Science", "English", "Hindi"]

    averages = {}

    for subject in subjects:
        averages[subject] = round(
            student_records[subject].mean(),
            2
        )

    strongest_subject = max(
        averages,
        key=averages.get
    )

    weakest_subject = min(
        averages,
        key=averages.get
    )

    # ==========================
    # Subject Graph Data
    # ==========================

    subject_names = [
        "Math",
        "Science",
        "English",
        "Hindi"
    ]

    subject_marks = [
        int(latest_record["Math"]),
        int(latest_record["Science"]),
        int(latest_record["English"]),
        int(latest_record["Hindi"])
    ]

    # ==========================
    # Growth Analysis
    # ==========================

    first_avg = performance[0]
    last_avg = performance[-1]

    improvement_percentage = round(
        ((last_avg - first_avg) / first_avg) * 100,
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

    # ==========================
    # AI Remark
    # ==========================

    remark = (
        f"{latest_record['Name']} has shown strong academic progress "
        f"over the last five years. {strongest_subject} is currently "
        f"the strongest subject, while additional focus on "
        f"{weakest_subject} is recommended. "
        f"The overall performance trend is positive with an improvement "
        f"of {improvement_percentage}%."
    )

    # ==========================
    # Render Dashboard
    # ==========================
    photo_path = f"images/{roll_no}.jpg"
    return render_template(
        "dashboard.html",
        student=latest_record,
        years=years,
        performance=performance,
        subject_names=subject_names,
        subject_marks=subject_marks,
        strongest_subject=strongest_subject,
        weakest_subject=weakest_subject,
        trend=trend,
        improvement_percentage=improvement_percentage,
        remark=remark,
        photo_path=photo_path
    )


if __name__ == "__main__":
    app.run(debug=True)