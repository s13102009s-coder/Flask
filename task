class Task:
    def __init__(self, name_task, content_task=""):
        self.name_task = name_task
        self.content_task = content_task

    def to_line(self):
        """Строка для сохранения в файл (как в твоём save_collection)"""
        if self.content_task:
            return f"{self.name_task} {self.content_task}"
        return self.name_task

    def __str__(self):
        return self.to_line()
