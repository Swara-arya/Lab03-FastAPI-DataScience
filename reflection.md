# Learning Reflection – Lab 3

## 1. Why did you select this particular application?

I selected the Student Performance Analysis API because student academic performance is a meaningful and practical problem. Marks, attendance and assignment scores can provide useful insights into students' academic progress.

## 2. How does your API address a data science problem?

The API processes student academic records and converts raw information into meaningful insights. It calculates statistical measures, identifies top performers, analyses attendance and classifies students based on their weighted performance scores.

## 3. What custom actions did you implement?

I implemented four major custom actions:

- Statistical summary using Pandas.
- Identification of top-performing students.
- Student performance classification using a weighted scoring formula.
- Attendance analysis to identify students with low attendance.

## 4. What is the significance of the OpenAPI specification?

The OpenAPI specification provides a standardised description of the API, including its endpoints, request methods, input parameters and response formats. FastAPI automatically generates this specification and provides interactive documentation through Swagger UI and ReDoc.

## 5. What challenges did you encounter, and how did you resolve them?

During development, I learned how to configure the Python environment, install the required libraries and run the FastAPI application using Uvicorn.

I also explored Swagger UI to test GET and POST requests. Understanding input validation, HTTP status codes and data processing using Pandas helped me improve my implementation.

## 6. What improvements would you make in the future?

In the future, I would like to integrate a database for permanent student record storage, support CSV uploads, create graphical dashboards and implement machine learning techniques to predict students who may require academic support.

## Conclusion

This laboratory exercise helped me understand how data science concepts can be integrated with API development. I gained practical experience with FastAPI, Pandas, Pydantic, Swagger UI and OpenAPI specifications.
