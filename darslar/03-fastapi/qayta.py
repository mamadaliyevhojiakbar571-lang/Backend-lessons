from fastapi import FastAPI

tasks = ["Kitob o'qish", "Misol ishlash"]

app = FastAPI()
@app.get("/")
def home():
    return {"xabar": "Salom "}

@app.get("/tasks")
def get_tasks():
    return {"tasks": tasks}