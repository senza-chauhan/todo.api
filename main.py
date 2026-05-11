from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import Optional, List

app = FastAPI(title="TodoAPI 2026")


# --- Data Model ---
class Todo(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False


# --- In-memory Database ---
todo_db = []


# --- Routes ---

@app.post("/todos/", response_model=Todo)
def create_todo(todo: Todo):
    if any(t.id == todo.id for t in todo_db):
        raise HTTPException(status_code=400, detail="ID already exists")
    todo_db.append(todo)
    return todo


@app.get("/todos/", response_model=List[Todo])
def get_all_todos(completed: Optional[bool] = Query(None)):
    """Get all todos with an optional filter for completion status."""
    if completed is None:
        return todo_db
    return [t for t in todo_db if t.completed == completed]


@app.get("/todos/{todo_id}", response_model=Todo)
def get_todo(todo_id: int):
    todo = next((t for t in todo_db if t.id == todo_id), None)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo


@app.put("/todos/{todo_id}", response_model=Todo)
def update_todo(todo_id: int, updated_todo: Todo):
    for index, todo in enumerate(todo_db):
        if todo.id == todo_id:
            todo_db[index] = updated_todo
            return updated_todo
    raise HTTPException(status_code=404, detail="Todo not found")


@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    for index, todo in enumerate(todo_db):
        if todo.id == todo_id:
            return todo_db.pop(index)
    raise HTTPException(status_code=404, detail="Todo not found")


# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
