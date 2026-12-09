
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import pandas as pd

# 1. Create FastAPI application
app = FastAPI(
    title="Student Performance Analysis API",
    description="An API for analysing student academic performance, marks and attendance.",
    version="1.0.0"
)

# 2. Sample student dataset
students = [
    {
        "student_id": 101,
        "name": "Aarav",
        "marks": 92,
        "attendance": 95,
        "assignment_score": 90
    },
    {
        "student_id": 102,
        "name": "Diya",
        "marks": 78,
        "attendance": 85,
        "assignment_score": 80
    },
    {
        "student_id": 103,
        "name": "Rohan",
        "marks": 65,
        "attendance": 70,
        "assignment_score": 68
    },
    {
        "student_id": 104,
        "name": "Ananya",
        "marks": 45,
        "attendance": 55,
        "assignment_score": 50
    },
    {
        "student_id": 105,
        "name": "Kabir",
        "marks": 88,
        "attendance": 92,
        "assignment_score": 85
    }
]


# 3. Input validation using Pydantic
class Student(BaseModel):
    student_id: int = Field(gt=0)
    name: str = Field(min_length=2)
    marks: float = Field(ge=0, le=100)
    attendance: float = Field(ge=0, le=100)
    assignment_score: float = Field(ge=0, le=100)


# 4. Calculate weighted performance score
def calculate_score(student):
    score = (
        student["marks"] * 0.60
        + student["assignment_score"] * 0.25
        + student["attendance"] * 0.15
    )
    return round(score, 2)


# 5. Classify student performance
def classify_student(student):
    score = calculate_score(student)

    if student["attendance"] < 60 or score < 50:
        return "At Risk"
    elif score >= 85:
        return "Excellent"
    elif score >= 70:
        return "Good"
    else:
        return "Average"


# ------------------------------------------------
# ENDPOINT 1: Welcome endpoint
# ------------------------------------------------

@app.get("/")
def home():
    return {
        "message": "Welcome to Student Performance Analysis API",
        "available_features": [
            "Student Records",
            "Performance Analysis",
            "Attendance Analysis",
            "Top Performers"
        ]
    }


# ------------------------------------------------
# ENDPOINT 2: Get all students
# ------------------------------------------------

@app.get("/students")
def get_students():
    return {
        "total_students": len(students),
        "students": students
    }


# ------------------------------------------------
# ENDPOINT 3: Get a particular student
# ------------------------------------------------

@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["student_id"] == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# ------------------------------------------------
# ENDPOINT 4: Add a new student
# ------------------------------------------------

@app.post("/students")
def add_student(student: Student):

    new_student = student.model_dump()

    for existing in students:
        if existing["student_id"] == new_student["student_id"]:
            raise HTTPException(
                status_code=409,
                detail="Student ID already exists"
            )

    students.append(new_student)

    return {
        "message": "Student added successfully",
        "student": new_student
    }


# ------------------------------------------------
# CUSTOM ACTION 1: Overall statistical summary
# ------------------------------------------------

@app.get("/analysis/summary")
def performance_summary():

    df = pd.DataFrame(students)

    return {
        "total_students": len(df),
        "average_marks": round(df["marks"].mean(), 2),
        "highest_marks": float(df["marks"].max()),
        "lowest_marks": float(df["marks"].min()),
        "average_attendance": round(
            df["attendance"].mean(), 2
        ),
        "average_assignment_score": round(
            df["assignment_score"].mean(), 2
        )
    }


# ------------------------------------------------
# CUSTOM ACTION 2: Identify top performers
# ------------------------------------------------

@app.get("/analysis/top-performers")
def top_performers():

    df = pd.DataFrame(students)

    df["performance_score"] = df.apply(
        lambda row: calculate_score(row.to_dict()),
        axis=1
    )

    top_students = df.sort_values(
        by="performance_score",
        ascending=False
    ).head(3)

    return {
        "top_performers": top_students.to_dict(
            orient="records"
        )
    }


# ------------------------------------------------
# CUSTOM ACTION 3: Classify student performance
# ------------------------------------------------

@app.post("/analysis/classify")
def classify_performance(student: Student):

    student_data = student.model_dump()

    return {
        "student_name": student_data["name"],
        "performance_score": calculate_score(student_data),
        "performance_category": classify_student(student_data)
    }


# ------------------------------------------------
# CUSTOM ACTION 4: Attendance analysis
# ------------------------------------------------

@app.get("/analysis/attendance")
def attendance_analysis():

    df = pd.DataFrame(students)

    low_attendance = df[
        df["attendance"] < 75
    ]

    return {
        "average_attendance": round(
            df["attendance"].mean(), 2
        ),
        "students_with_low_attendance":
            low_attendance.to_dict(orient="records"),
        "low_attendance_count": len(low_attendance)
    }


# ------------------------------------------------
# OPENAPI SPECIFICATION EXPORT
# ------------------------------------------------

@app.get("/export-openapi")
def export_openapi():
    return app.openapi()
