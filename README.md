# Student Performance ML UI

A machine learning-based student performance analysis system that allows students to log in using their roll number and view their academic performance, improvement trends, and subject-wise insights over the last 5 years.

---

## Features

- Student login system using Roll Number
- Displays student details and profile image
- Performance analysis over 5 years
- Subject-wise marks visualization
- Improvement tracking
- Strongest and weakest subject detection
- Performance remarks generation
- Graphical representation of student progress

---

## Tech Stack

### Frontend
- HTML
- CSS

### Backend
- Python
- Flask

### Machine Learning
- Pandas
- NumPy
- Custom Analysis Logic

### Data Storage
- CSV Dataset

---

## Project Structure

```text
STUDENT_PERFORMANCE_ML_UI/
│── .venv/
│── data/
│   └── student_performance.csv
│
│── ml/
│   ├── analysis.py
│   └── remarks.py
│
│── models/
│
│── static/
│   ├── css/
│   │   └── style.css
│   │
│   └── images/
│       ├── R001.jpg
│       ├── R002.jpg
│       └── ...
│
│── templates/
│   ├── login.html
│   └── dashboard.html
│
│── .gitignore
│── app.py
│── main.py
