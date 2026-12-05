
from database import Database
from task import Task


class TaskManager:
    def __init__(self, db_path="data/taskflow.db"):
        self.db = Database(db_path)

    def validate_task(self, task):
        if not task.title or not task.title.strip():
            raise ValueError("Task title cannot be empty.")

        if task.priority not in ("Low", "Medium", "High"):
            raise ValueError("Invalid task priority.")

        if task.status not in ("Open", "In Progress", "Completed"):
            raise ValueError("Invalid task status.")

    def add_task(self, task):
        self.validate_task(task)

        query = """
            INSERT INTO tasks
            (title, description, assignee, priority, status, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
        """

        params = (
            task.title,
            task.description,
            task.assignee,
            task.priority,
            task.status,
            task.created_at
        )

        task.id = self.db.execute(query, params)
        return task.id

    def get_all_tasks(self):
        query = "SELECT * FROM tasks"
        rows = self.db.fetch_all(query)

        return [Task(*row[1:], id=row[0]) for row in rows]

    def get_task_by_id(self, task_id):
        query = "SELECT * FROM tasks WHERE id = ?"
        row = self.db.fetch_one(query, (task_id,))

        if row:
            return Task(*row[1:], id=row[0])

        return None

    def update_task(self, task):
        self.validate_task(task)

        if self.get_task_by_id(task.id) is None:
            raise ValueError("Task not found.")

        query = """
            UPDATE tasks
            SET title = ?, description = ?, assignee = ?,
                priority = ?, status = ?
            WHERE id = ?
        """

        params = (
            task.title,
            task.description,
            task.assignee,
            task.priority,
            task.status,
            task.id
        )

        self.db.execute(query, params)

    def delete_task(self, task_id):
        if self.get_task_by_id(task_id) is None:
            raise ValueError("Task not found.")

        query = "DELETE FROM tasks WHERE id = ?"
        self.db.execute(query, (task_id,))



if __name__ == "__main__":
    from tempfile import TemporaryDirectory
    from pathlib import Path
    from datetime import datetime

    with TemporaryDirectory() as temp_dir:
        db_path = Path(temp_dir) / "test_taskflow.db"
        manager = TaskManager(db_path)

        # Test task creation
        task = Task("Test Task")
        manager.add_task(task)

        # Test retrieval and default values
        saved = manager.get_task_by_id(task.id)

        assert saved is not None
        assert saved.id == task.id
        assert saved.id > 0
        assert saved.title == "Test Task"
        assert saved.description is None
        assert saved.assignee is None
        assert saved.priority == "Medium"
        assert saved.status == "Open"
        assert saved.created_at == task.created_at

        datetime.fromisoformat(saved.created_at)

        print("PASS: Task creation and default values")

        # Test listing tasks
        assert len(manager.get_all_tasks()) == 1

        print("PASS: List tasks")

        # Test updating a task
        saved.title = "Updated Task"
        saved.description = "Test description"
        saved.assignee = "Ahmed"
        saved.priority = "High"
        saved.status = "Completed"

        manager.update_task(saved)
        updated = manager.get_task_by_id(saved.id)

        assert updated.title == "Updated Task"
        assert updated.description == "Test description"
        assert updated.assignee == "Ahmed"
        assert updated.priority == "High"
        assert updated.status == "Completed"
        assert updated.created_at == task.created_at

        print("PASS: Update task")

        # Test persistence
        manager = TaskManager(db_path)
        assert manager.get_task_by_id(saved.id) is not None

        print("PASS: Database persistence")

        # Test deleting a task
        manager.delete_task(saved.id)

        assert manager.get_task_by_id(saved.id) is None
        assert len(manager.get_all_tasks()) == 0

        print("PASS: Delete task")

        print("\nAll tests passed successfully!")
