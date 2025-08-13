# app/routers/crud.py
from . import models
from ..database import database

async def get_tasks():
    query = models.tasks.select()
    return await database.fetch_all(query)

async def create_task(task):
    query = models.tasks.insert().values(title=task.title)
    task_id = await database.execute(query)
    return {**task.dict(), "id": task_id}
