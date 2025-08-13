from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List

router = APIRouter()

class Task(BaseModel):
    id: int
    text: str
    completed: bool = False

# In-memory store (reset on server restart)
tasks: List[Task] = []

@router.get("/tasks", response_model=List[Task])
def list_tasks():
    return tasks

@router.post("/tasks", response_model=Task, status_code=201)
def create_task(task: Task):
    if any(t.id == task.id for t in tasks):
        raise HTTPException(status_code=400, detail="Task with this id already exists")
    tasks.append(task)
    return task

@router.put("/tasks/{task_id}", response_model=Task)
def toggle_task(task_id: int):
    for t in tasks:
        if t.id == task_id:
            t.completed = not t.completed
            return t
    raise HTTPException(status_code=404, detail="Task not found")

@router.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    for i, t in enumerate(tasks):
        if t.id == task_id:
            tasks.pop(i)
            return
    raise HTTPException(status_code=404, detail="Task not found")
