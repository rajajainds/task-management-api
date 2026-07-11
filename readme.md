# Task Manager API

A REST API for managing tasks built with FastAPI, PostgreSQL, and SQLAlchemy.

## Stack
- **FastAPI** — API framework
- **PostgreSQL** — database
- **SQLAlchemy** — ORM
- **Pydantic** — request validation

## Setup

```bash
pip install -r requirements.txt
```

Create the database in PostgreSQL:
```sql
CREATE DATABASE taskdb;
```

Update `DATABASE_URL` in `db.py` with your credentials, then run:
```bash
uvicorn main:app --reload
```

API docs available at `http://localhost:8000/docs`

## Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| POST | /tasks | Create a task |
| GET | /tasks | Get all tasks |
| GET | /tasks/{id} | Get task by ID |
| PUT | /tasks/{id} | Update a task |
| DELETE | /tasks/{id} | Delete a task |

## Task Status Values
`pending` · `in_progress` · `done`