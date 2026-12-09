import os
from config import NAME_FILE_SAVES
from task import Task


class StorageManager:
    def __init__(self, file_name=NAME_FILE_SAVES):
        self.file_name = file_name

    def load_collection(self, task_list=None):
      
        if task_list is None:
            task_list = []
        if not os.path.exists(self.file_name):
            return task_list
        with open(self.file_name, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if line:
                    task_list.append(Task(line))
        return task_list

    def save_collection(self, task_list):
        
        with open(self.file_name, 'w', encoding='utf-8') as file:
            for task in task_list:
                file.writelines(f"{task}\n")
