# Student Performance Analysis API

**Lab 3: Creating FastAPI Service with Custom Actions and OpenAPI Specification**

**Student Name:** [Your Name]  
**Registration Number:** [Your Registration Number]  
**Course:** B.Sc. Data Science – Third Year

## 1. Project Overview

The Student Performance Analysis API is a RESTful web service developed using Python, FastAPI and Pandas.

It analyses students' academic performance based on examination marks, attendance and assignment scores. It helps identify top performers, calculate statistical summaries, classify students and detect low attendance.

## 2. Problem Statement

Educational institutions maintain academic records containing student marks, attendance and assignment scores. Analysing these records manually can be time-consuming.

This API provides an automated way to process student data and generate meaningful academic insights.

## 3. Objectives

- Develop a RESTful API using FastAPI.
- Analyse academic performance using Pandas.
- Calculate descriptive statistics.
- Identify top-performing students.
- Classify students based on weighted performance scores.
- Detect students with low attendance.
- Explore automatically generated OpenAPI documentation.

## 4. Technologies Used

- Python
- FastAPI
- Uvicorn
- Pandas
- Pydantic
- Swagger UI
- GitHub

## 5. Dataset Description

The project uses five sample student records initially stored in the Python application.

Each record contains:
- Student ID
- Student Name
- Examination Marks
- Attendance Percentage
- Assignment Score

The sample data is used to demonstrate data processing and analysis operations.

## 6. Performance Calculation

The application calculates a weighted performance score:

Score = (Marks × 0.60) + (Assignment Score × 0.25) + (Attendance × 0.15)

Performance categories:

- 85–100: Excellent
- 70–84.99: Good
- 50–69.99: Average
- Below 50: At Risk

Students with attendance below 60% are also classified as At Risk.

## 7. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome message |
| GET | /students | Retrieve all students |
| GET | /students/{student_id} | Retrieve a student |
| POST | /students | Add a student |
| GET | /analysis/summary | Statistical summary |
| GET | /analysis/top-performers | Identify top performers |
| POST | /analysis/classify | Classify performance |
| GET | /analysis/attendance | Analyse attendance |
| GET | /export-openapi | Export OpenAPI specification |

## 8. Custom Actions

1. **Statistical Summary:** Calculates average, highest and lowest marks and average attendance.
2. **Top Performers:** Identifies the top three students using weighted performance scores.
3. **Performance Classification:** Categorises students based on academic performance.
4. **Attendance Analysis:** Identifies students with attendance below 75%.

## 9. Installation and Execution

Install Python and create a virtual environment.

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Run the application:

```bash
uvicorn main:app --reload
```

Open the following URLs:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
- OpenAPI JSON: http://127.0.0.1:8000/openapi.json

## 10. Input Validation and Error Handling

Pydantic validates student information.

- Marks must be between 0 and 100.
- Attendance must be between 0 and 100.
- Assignment scores must be between 0 and 100.
- Student IDs must be positive.
- Student names must contain at least two characters.
- Duplicate student IDs return HTTP 409.
- Invalid input returns HTTP 422.
- Missing students return HTTP 404.

## 11. Results

The application successfully performed statistical analysis, student classification, top-performer identification and attendance analysis.

The API was tested using Swagger UI with valid and invalid inputs.

## 12. Learning Outcomes

Through this project, I learned to:

- Develop RESTful APIs using FastAPI.
- Use GET and POST HTTP methods.
- Process data using Pandas.
- Implement custom analytical functions.
- Validate inputs using Pydantic.
- Explore Swagger UI and OpenAPI specifications.
- Test API endpoints and handle errors.
- Manage project files using GitHub.

## 13. Future Improvements

- Integrate a database for permanent student records.
- Add visual analytics and graphical reports.
- Implement machine learning for student performance prediction.
- Support CSV dataset uploads.
- Develop a frontend dashboard.

## 14. Repository

GitHub Repository: https://github.com/Swara-arya/Lab03-FastAPI-DataScience
