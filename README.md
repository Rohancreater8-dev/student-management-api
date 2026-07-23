# Student Management API

A simple Student Management REST API built with FastAPI.

## Features

- Create a student
- Get all students
- Get a student by ID
- Update a student
- Delete a student
- Input validation using Pydantic

## Technologies Used

- FastAPI
- Pydantic
- Uvicorn

## Run the project

```bash
uvicorn main:app --reload
```

Open the API docs at:

```
http://127.0.0.1:8000/docs
```

## What I Learned

- Building REST APIs with FastAPI
- Creating CRUD operations (Create, Read, Update, Delete)
- Using Pydantic for request validation
- Handling errors with HTTPException
- Defining path parameters
- Returning appropriate HTTP status codes
- Testing APIs with Swagger UI (`/docs`)
- Organizing a basic FastAPI project
