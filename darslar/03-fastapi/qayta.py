from fastapi import FastAPI, HTTPException

tasks = ["Kitob o'qish", "Misol ishlash"]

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
