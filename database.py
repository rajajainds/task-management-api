from sqlalchemy.orm import Session
from fastapi import HTTPException
from db import TaskModel
from models import TaskCreate, TaskUpdate, TaskResponse


def create_task(task: TaskCreate, db: Session) -> TaskResponse:
    new_task = TaskModel(
        title=task.title,
        description=task.description,
        status=task.status
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)  # gets the auto-generated id back from postgres
    return TaskResponse(
        id=new_task.id,
        title=new_task.title,
        description=new_task.description,
        status=new_task.status
    )


def get_all_tasks(db: Session) -> list[TaskResponse]:
    tasks = db.query(TaskModel).all()
    return [
        TaskResponse(
            id=t.id,
            title=t.title,
            description=t.description,
            status=t.status
        )
        for t in tasks
    ]


def get_task_by_id(task_id: int, db: Session) -> TaskResponse:
    task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail=f"Task {task_id} not found")
    return TaskResponse(
        id=task.id,
        title=task.title,
        description=task.description,
        status=task.status
    )


def update_task(task_id: int, task_update: TaskUpdate, db: Session) -> TaskResponse:
    task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail=f"Task {task_id} not found")

    # Only update fields that were actually sent
    update_data = task_update.model_dump(exclude_none=True)
    for key, value in update_data.items():
        setattr(task, key, value)

    db.commit()
    db.refresh(task)
    return TaskResponse(
        id=task.id,
        title=task.title,
        description=task.description,
        status=task.status
    )


def delete_task(task_id: int, db: Session) -> dict:
    task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail=f"Task {task_id} not found")

    db.delete(task)
    db.commit()
    return {"message": f"Task {task_id} deleted successfully"}
