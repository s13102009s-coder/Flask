import uuid
from datetime import datetime

class Task:
    def __init__(self, title, description="", status="new", author="User", task_id=None, created_at=None):
        self.id = task_id if task_id else str(uuid.uuid4())
        self.title = title
        self.description = description
        self.status = status
        self.author = author
        self.created_at = created_at if created_at else datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "author": self.author,
            "created_at": self.created_at
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            title=data.get("title"),
            description=data.get("description", ""),
            status=data.get("status", "new"),
            author=data.get("author", "User"),
            task_id=data.get("id"),
            created_at=data.get("created_at")
        )
