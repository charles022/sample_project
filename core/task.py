import datetime

class Task:
    def __init__(self, description, created_at=None, completed=False):
        self.description = description
        self.created_at = created_at if created_at else datetime.datetime.now().isoformat()
        self.completed = completed

    def to_dict(self):
        return {
            "description": self.description,
            "created_at": self.created_at,
            "completed": self.completed
        }

    @staticmethod
    def from_dict(data):
        return Task(
            description=data["description"],
            created_at=data.get("created_at"),
            completed=data.get("completed", False)
        )

    def __str__(self):
        status = "[x]" if self.completed else "[ ]"
        return f"{status} {self.description} (Created: {self.created_at})"
