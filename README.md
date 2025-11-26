# FastAPI To-Do API

A simple, clean, and fully functional **RESTful To-Do API** built with FastAPI. Perfect for learning or as a starting point for bigger projects.

## Features
- Create, read, update, and delete tasks  
- Toggle task completion  
- Automatic interactive documentation (Swagger UI)  
- Proper HTTP status codes & error handling  
- In-memory storage (great for demos and learning)

## Endpoints

| Method | Endpoint             | Description                  |
|--------|----------------------|------------------------------|
| GET    | `/`                  | Welcome message              |
| GET    | `/tasks`             | List all tasks               |
| GET    | `/tasks/{id}`        | Get one task                 |
| POST   | `/tasks`             | Create a new task            |
| PATCH  | `/tasks/{id}`        | Toggle completed status      |
| DELETE | `/tasks/{id}`        | Delete a task                |

## Quick Start

```bash
# 1. Clone the repo
git clone https://github.com/your-username/fastapi-todo-api.git
cd fastapi-todo-api

# 2. Install dependencies
pip install fastapi uvicorn

# 3. Run the server
uvicorn main:app --reload
Open your browser → http://127.0.0.1:8000/docs
You’ll get a beautiful interactive API tester!
Example Requests
Create a task (POST /tasks)
JSON{
  "title": "Learn FastAPI",
  "description": "It's actually really fun and easy!"
}
Mark as completed (PATCH /tasks/1)
JSON{
  "completed": true
}

Tech Stack

FastAPI
Pydantic (for validation)
Uvicorn (server)

Perfect little project to learn modern Python APIs!

Star this repo if it helped you!
