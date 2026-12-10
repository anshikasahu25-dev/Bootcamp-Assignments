
from typing import Annotated

from fastapi import FastAPI, HTTPException, Path, Header
from pydantic import BaseModel, Field
from psycopg.errors import UniqueViolation

from campus_api import auth
from campus_api.database import get_conn
from campus_api.routers.events import router as events_router
app = FastAPI(title="Campus API")


# HOME API
@app.get("/")
def home():
    return {"message": "Welcome to Campus API"}


# TASK APIs
tasks = []
next_id = 1


class TaskIn(BaseModel):
    title: str
    completed: bool = False


@app.post("/tasks")
def create_task(task: TaskIn):
    global next_id
    new_task = {
        "id": next_id,
        "title": task.title,
        "completed": task.completed
    }
    tasks.append(new_task)
    next_id += 1
    return new_task


@app.get("/tasks")
def get_tasks():
    return tasks


@app.get("/tasks/{task_id}")
def get_task(task_id: Annotated[int, Path(gt=0)]):
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise HTTPException(404, "Task not found")


@app.put("/tasks/{task_id}")
def update_task(task_id: Annotated[int, Path(gt=0)], updated_task: TaskIn):
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = updated_task.title
            task["completed"] = updated_task.completed
            return task
    raise HTTPException(404, "Task not found")


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: Annotated[int, Path(gt=0)]):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return
    raise HTTPException(404, "Task not found")


# REGISTER API
class RegisterIn(BaseModel):
    email: str
    password: str = Field(min_length=8)


@app.post("/register")
def register(user: RegisterIn):
    email = user.email.strip().lower()
    hashed = auth.hash_password(user.password)

    try:
        with get_conn() as conn:
            conn.execute(
                "INSERT INTO users (email, password_hash) VALUES (%s, %s)",
                (email, hashed)
            )
    except UniqueViolation:
        raise HTTPException(409, "Email already registered")

    return {"message": "User registered successfully"}


# LOGIN API
class LoginIn(BaseModel):
    email: str
    password: str


@app.post("/login")
def login(user: LoginIn):
    email = user.email.strip().lower()

    with get_conn() as conn:
        cur = conn.execute(
            "SELECT * FROM users WHERE email = %s",
            (email,)
        )
        row = cur.fetchone()

    if row is None:
        raise HTTPException(401, "Invalid email or password")

    if not auth.verify_password(user.password, row["password_hash"]):
        raise HTTPException(401, "Invalid email or password")

    token = auth.make_token(row["email"])

    return {
        "access_token": token,
        "token_type": "bearer"
    }


# PROTECTED ME API
@app.get("/me")
def me(authorization: str = Header(None)):
    print(f"Authorization value is {authorization}")
    email = auth.check_token(authorization)
    return {"email": email}
app.include_router(events_router)


