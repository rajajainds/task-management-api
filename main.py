from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from models import TaskCreate, TaskUpdate, TaskResponse
from db import get_db, init_db
import database

app = FastAPI(
    title="Task Manager API",
    description="A simple CRUD API for managing tasks",
    version="1.0.0"
)


@app.on_event("startup")
def startup():
    init_db()  # creates the tasks table on startup if it doesn't exist


@app.post("/tasks", response_model=TaskResponse, status_code=201)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    return database.create_task(task, db)


@app.get("/tasks", response_model=list[TaskResponse])
def get_all_tasks(db: Session = Depends(get_db)):
    return database.get_all_tasks(db)


@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    return database.get_task_by_id(task_id, db)


@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task: TaskUpdate, db: Session = Depends(get_db)):
    return database.update_task(task_id, task, db)


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    return database.delete_task(task_id, db)
