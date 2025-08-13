# app/routers/todos.py
from fastapi import APIRouter
from pydantic import BaseModel
from typing import List
from . import crud

router = APIRouter()

class TaskIn(BaseModel):
    title: str

class TaskOut(TaskIn):
    id: int

@router.get("/tasks", response_model=List[TaskOut])
async def get_tasks():
    return await crud.get_tasks()

@router.post("/tasks", response_model=TaskOut)
async def create_task(task: TaskIn):
    return await crud.create_task(task)
