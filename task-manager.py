from storage import StorageManager
from interface import Interface
from task import Task


class TaskManager:
    def __init__(self):
        self.storage = StorageManager()
        self.collection = self.storage.load_collection([])
        self.interface = Interface(self)


    def create_task(self, name_task, content_task=""):
        """Создание задачи (твой create_task)"""
        if len(name_task) > 0 and name_task not in [str(t) for t in self.collection]:
            if content_task is not None and len(content_task) >= 1:
                full_task = Task(name_task, content_task)
                self.collection.append(full_task)
                self.storage.save_collection(self.collection)
                return True
        return False

    def edited_task(self, index, new_name):
        """Изменение задачи (твой edited_task)"""
        if 0 <= index < len(self.collection):
            self.collection[index] = Task(new_name)
            self.storage.save_collection(self.collection)
            return True
        return False

    def deleated_task(self, index):
        """Удаление задачи (твой deleated_task)"""
        if 0 <= index < len(self.collection):
            self.collection.pop(index)
            self.storage.save_collection(self.collection)
            return True
        return False


    def run(self):
        self.interface.root.mainloop()
