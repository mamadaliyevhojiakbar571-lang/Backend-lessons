from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

tasks = ["Kitob o'qish", "Misol ishlash"]


class TaskCreate(BaseModel):
    title: str


app = FastAPI()


@app.get("/")
def home():
    return {"xabar": "Salom"}


@app.get("/tasks")
def get_tasks():
    return {"tasks": tasks}


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    if task_id < 0 or task_id >= len(tasks):
        raise HTTPException(status_code=404, detail="Vazifa topilmadi")
    return {"task": tasks[task_id]}


@app.post("/tasks", status_code=201)
def add_task(task: TaskCreate):
    tasks.append(task.title)
    return {"id": len(tasks) - 1, "title": task.title}
