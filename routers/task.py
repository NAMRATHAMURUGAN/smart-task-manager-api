from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import logging

from models.database import SessionLocal
from models.user import User
from models.task import Task

from schemas.task_schema import TaskCreate

from services.task_service import categorize
from services.auth_service import verify_token

router = APIRouter()


# ------------------------
# Create Task
# ------------------------

@router.post("/tasks")
def add_task(

    task: TaskCreate,

    username: str = Depends(verify_token)

):

    db: Session = SessionLocal()

    user = db.query(User).filter(
        User.username == username
    ).first()

    priority = categorize(task.task)

    new_task = Task(
        task=task.task,
        priority=priority,
        user_id=user.id
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    logging.info(
        f"Task '{new_task.task}' created by user '{username}'. Priority: {priority}"
    )

    db.close()

    return {
        "message": "Task Added",
        "priority": priority
    }


# ------------------------
# Get Tasks
# ------------------------

@router.get("/tasks")
def get_tasks(

    username: str = Depends(verify_token)

):

    db: Session = SessionLocal()

    user = db.query(User).filter(
        User.username == username
    ).first()

    tasks = db.query(Task).filter(
        Task.user_id == user.id
    ).all()

    logging.info(
        f"{len(tasks)} task(s) retrieved for user '{username}'."
    )

    db.close()

    return tasks


# ------------------------
# Delete Task
# ------------------------

@router.delete("/tasks/{id}")
def delete_task(

    id: int,

    username: str = Depends(verify_token)

):

    db: Session = SessionLocal()

    user = db.query(User).filter(
        User.username == username
    ).first()

    task = db.query(Task).filter(
        Task.id == id,
        Task.user_id == user.id
    ).first()

    if not task:

        logging.warning(
            f"User '{username}' attempted to delete non-existent task ID {id}."
        )

        db.close()

        return {
            "message": "Task not found"
        }

    logging.info(
        f"Task '{task.task}' (ID: {task.id}) deleted by user '{username}'."
    )

    db.delete(task)
    db.commit()

    db.close()

    return {
        "message": "Task Deleted"
    }