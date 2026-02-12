#
#  Import LIBRARIES
import sqlite3
from typing import Any

from fastapi import FastAPI

#  Import FILES
from models.models import Task

#  _______________________
#


app = FastAPI(title="taskMaster pro api")


@app.get(path="/")
def main() -> dict[str, str]:
    return {"message": "Hello World"}


#  DATABASE Helper Function
def db_query(sql: str, params: tuple[Any, ...] = (), is_select: bool = False) -> list[tuple[Any, ...]] | None:
    with sqlite3.connect(database="tasks.db") as conn:
        cursor: cursor = conn.cursor()
        cursor.execute(sql, params)
        if is_select:
            return cursor.fetchall()
        conn.commit()


#  Create TABLE on startup
db_query(
    sql="""
    CREATE TABLE IF NOT EXISTS tasks(
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        title TEXT NOT NULL, 
        completed INTEGER DEFAULT 0)
"""
)


# API CRUD Endpoints
@app.get(path="/tasks")
def get_tasks() -> list[dict[str, bool | int | str]]:
    #  Type Hinting OPTION 1
    # result: list[tuple[Any, ...]] | None= db_query(sql="SELECT * From tasks", is_select=True)
    # rows: list[tuple[int, str, int]]= cast(list[tuple[int, str, int]], result)
    #  Type Hinting OPTION 2
    rows: list[tuple[int, str, int]] | None = db_query(sql="SELECT * From tasks", is_select=True)
    # This crashes the app if rows is None, effectively telling the type checker: "Beyond this line, rows is definitely NOT None"
    assert rows is not None
    #  Type Hinting ORIGINAL OPTION
    # rows: list[tuple[int, str, int]] = db_query(sql="SELECT * From tasks", is_select=True)
    return [{"id": r[0], "title": r[1], "completed": bool(r[2])} for r in rows]


@app.post(path="/tasks")
def add_task(task: Task) -> dict[str, str]:
    db_query(sql="INSERT INTO tasks (title, completed) VALUES (?,?)", params=(task.title, int(task.completed)))
    return {"message": "Task added successfully"}


@app.put(path="/tasks/(task_id)")
def update_task(task_id: int) -> dict[str, str]:
    db_query(sql="UPDATE tasks SET completed = 1 WHERE id = ?", params=(task_id,))
    return {"message": "Task (task_id) marked as completed "}


@app.delete(path="/tasks/(task_id)")
def delete_task(task_id: int) -> dict[str, str]:
    db_query(
        sql="delete from tasks where id = ?",
        params=(task_id,),
    )
    return {"message": "Task deleted successfully"}


# def get_db_connection():
# conn = sqlite3.connect('tasks.db')
# conn.row factory = sqlite3.Row

# def db_query(query: str, params: tuple = ()):
#     with sqlite3.connect("tasks.db") as conn:
#         cursor = conn.cursor()
#         cursor execute(query, params)
#         conn.commit()
#         return cursor fetchall()


#
#  Import LIBRARIES
#  Import FILES
#  _______________________
#
