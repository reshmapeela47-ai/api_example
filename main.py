from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import statistics

app = FastAPI()

# Data model for a task
class Task(BaseModel):
    project_type: str
    task_type: str
    task_count: int
    completion_time: float  # in minutes

# Mock database
tasks_db: List[Task] = []

@app.post("/add_task/")
def add_task(task: Task):
    tasks_db.append(task)
    return {"message": "Task added successfully", "total_tasks": len(tasks_db)}

@app.get("/summary/")
def summary():
    if not tasks_db:
        return {"message": "No tasks available"}

    avg_time = statistics.mean([t.completion_time for t in tasks_db])
    most_common_task = max(set([t.task_type for t in tasks_db]), key=[t.task_type for t in tasks_db].count)

    return {
        "total_tasks": len(tasks_db),
        "average_completion_time": avg_time,
        "most_common_task": most_common_task
    }

@app.get("/productivity/")
def productivity():
    if not tasks_db:
        return {"message": "No tasks available"}

    # Sort tasks by completion_time
    sorted_tasks = sorted(tasks_db, key=lambda x: x.completion_time, reverse=True)

    # Take top 20% of tasks
    cutoff = max(1, len(sorted_tasks) // 5)
    bottlenecks = sorted_tasks[:cutoff]

    return {
        "bottlenecks": [{"task_type": t.task_type, "completion_time": t.completion_time} for t in bottlenecks],
        "insight": "These tasks take the longest and could be slowing overall productivity."
    }
