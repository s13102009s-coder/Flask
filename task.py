class Task:
    def __init__(self, name_task, content_task=""):
        self.name_task = name_task
        self.content_task = content_task

    def to_dict(self):
        """Превращает объект в словарь для JSON"""
        return {
            "name_task": self.name_task,
            "content_task": self.content_task,
        }

    @classmethod
    def from_dict(cls, data):
        """Создаёт объект Task из словаря"""
        return cls(
            name_task=data.get("name_task", ""),
            content_task=data.get("content_task", ""),
        )

    def to_line(self):
        """Строка для отображения в Listbox"""
        if self.content_task:
            return f"{self.name_task} {self.content_task}"
        return self.name_task

    def __str__(self):
        return self.to_line()
