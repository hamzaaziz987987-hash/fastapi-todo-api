from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import Optional

app = FastAPI()


task_list = {
    1: {
        "title": "wash car",
        "description": "get the hose and wash the car",
        "completed": False,
    }
}


@app.get("/tasks")
def get_all_tasks():
    return task_list


@app.get("/tasks/{task_id}")  # build the url path here
def get_one_task(task_id: int):
    if task_id not in task_list:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Task not found"
        )
    return task_list[task_id]


# this defines how a new task should look
class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = (
        None  # none is default value if the description isint given. its only possible bec of Optional
    )


# create task function
@app.post(
    "/tasks", status_code=status.HTTP_201_CREATED
)  # the "/tasks" has to be put there bec "/tasks" = the exact web address where people can go to see all tasks.
# it tells the code "when someone visits the address /tasks using the GET method (normal browser visit),run the function get_all_tasks() and send back whatever it returns.”
# the status_code=status.HTTP_201_CREATED line is for custom error 201 is standard for creating something
def make_task(
    task: TaskCreate,  # this asks user for a task in the requirements specified in TaskCreate class. remember that variable: type of input is used else where like for eg variable:str
):
    new_id = (
        max(task_list.keys()) + 1 if task_list else 1
    )  # Find the next ID. the .keys here gives all keys from task_list. if there is nothing in task_list it returns false

    # Create the new task
    new_task = {
        "title": task.title,
        "description": task.description,
        "completed": False,
    }

    task_list[new_id] = new_task

    # Return the created task with its ID
    return {
        "id": new_id,
        **new_task,
    }  # this returns for eg {id:5   ,"title": "wash car","description": "get the hose and wash the car","completed": False, }
    # all in the same dictionary


class ToggleCompleted(BaseModel):
    completed: bool


@app.patch("/tasks/{task_id}")
def toggle_task_completed(task_id: int, data: ToggleCompleted):
    if task_id not in task_list:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Task not found"
        )

    task_list[task_id]["completed"] = data.completed
    return task_list[task_id]


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    if task_id not in task_list:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Task not found"
        )

    deleted_task = task_list.pop(task_id)  # removes it and returns it
    return {"message": "Task deleted successfully", "deleted_task": deleted_task}


@app.get("/")
def root():
    return {"message": "Your API is working! Go to /docs to test"}


#   uvicorn fastapi_project:app --reload
#   http://127.0.0.1:8000/docs
