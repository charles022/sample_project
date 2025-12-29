from data.storage import load_tasks, save_tasks
from core.task import Task

class TaskManager:
    def __init__(self):
        self.tasks = load_tasks()

    def add_task(self, description):
        new_task = Task(description)
        self.tasks.append(new_task)
        self._save()
        print(f"Task added: {description}")

    def list_tasks(self):
        if not self.tasks:
            print("No tasks found.")
            return
        for index, task in enumerate(self.tasks):
            print(f"{index + 1}. {task}")

    def complete_task(self, index):
        try:
            task = self.tasks[index - 1]
            task.completed = True
            self._save()
            print(f"Task marked as complete: {task.description}")
        except IndexError:
            print("Invalid task number.")

    def delete_task(self, index):
        try:
            task = self.tasks.pop(index - 1)
            self._save()
            print(f"Task deleted: {task.description}")
        except IndexError:
            print("Invalid task number.")

    def _save(self):
        save_tasks(self.tasks)
