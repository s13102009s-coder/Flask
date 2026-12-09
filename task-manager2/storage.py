import json
import os
from task import Task

class StorageManager:
    def __init__(self, filename="tasks.json"):
        self.filename = filename

    def load(self):
        if not os.path.exists(self.filename):
            return []
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return [Task.from_dict(item) for item in data]
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def save(self, tasks):
        with open(self.filename, 'w', encoding='utf-8') as f:
            json.dump([task.to_dict() for task in tasks], f, ensure_ascii=False, indent=4)

    def add(self, task, tasks):
        tasks.append(task)
        self.save(tasks)

    def update(self, task_id, updated_data, tasks):
        for task in tasks:
            if task.id == task_id:
                task.title = updated_data.get("title", task.title)
                task.description = updated_data.get("description", task.description)
                task.status = updated_data.get("status", task.status)
                break
        self.save(tasks)

    def delete(self, task_id, tasks):
        tasks[:] = [t for t in tasks if t.id != task_id]
        self.save(tasks)
