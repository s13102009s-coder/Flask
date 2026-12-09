import json
import os
from config import NAME_FILE_SAVES
from task import Task


class StorageManager:
    def __init__(self, file_name=NAME_FILE_SAVES):
        self.file_name = file_name

    def load(self, task_list=None):
        """Загрузка из JSON (аналог твоей load_collection)"""
        if task_list is None:
            task_list = []
        if not os.path.exists(self.file_name):
            return task_list
        try:
            with open(self.file_name, "r", encoding="utf-8") as file:
                data = json.load(file)
                return [Task.from_dict(item) for item in data]
        except (json.JSONDecodeError, KeyError):
            return task_list

    def save(self, task_list):
        """Сохранение в JSON (аналог твоей save_collection)"""
        with open(self.file_name, "w", encoding="utf-8") as file:
            json.dump([task.to_dict() for task in task_list], file, ensure_ascii=False, indent=4)

    # --- методы из задания (add / update / delete) ---
    def add(self, task):
        tasks = self.load()
        tasks.append(task)
        self.save(tasks)

    def update(self, index, updated_task):
        tasks = self.load()
        if 0 <= index < len(tasks):
            tasks[index] = updated_task
            self.save(tasks)

    def delete(self, index):
        tasks = self.load()
        if 0 <= index < len(tasks):
            tasks.pop(index)
            self.save(tasks)
