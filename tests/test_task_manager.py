
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from datetime import datetime
from time import perf_counter
from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "src")
)

from task import Task
from task_manager import TaskManager
from main import CLI


class TestTaskManager(unittest.TestCase):

    def setUp(self):
        self.temp_dir = TemporaryDirectory()
        self.db_path = Path(self.temp_dir.name) / "test.db"
        self.manager = TaskManager(self.db_path)

    def tearDown(self):
        self.temp_dir.cleanup()

    def create_sample_task(self):
        task = Task("Sample Task")
        self.manager.add_task(task)
        return task

    # Functional tests

    def test_01_create_task(self):
        task = Task("Test Task", "Test description")
        self.manager.add_task(task)

        saved = self.manager.get_task_by_id(task.id)

        self.assertEqual(saved.title, "Test Task")
        self.assertEqual(saved.description, "Test description")

    def test_02_default_values(self):
        task = self.create_sample_task()
        saved = self.manager.get_task_by_id(task.id)

        self.assertIsNone(saved.description)
        self.assertIsNone(saved.assignee)
        self.assertEqual(saved.priority, "Medium")
        self.assertEqual(saved.status, "Open")

    def test_03_unique_id_and_timestamp(self):
        first = self.create_sample_task()
        second = self.create_sample_task()

        self.assertGreater(first.id, 0)
        self.assertNotEqual(first.id, second.id)

        self.assertIsInstance(
            datetime.fromisoformat(first.created_at),
            datetime
        )

        saved = self.manager.get_task_by_id(first.id)
        self.assertEqual(saved.created_at, first.created_at)

    def test_04_list_tasks(self):
        self.create_sample_task()
        self.create_sample_task()
        self.create_sample_task()

        self.assertEqual(len(self.manager.get_all_tasks()), 3)

    def test_05_view_task(self):
        task = self.create_sample_task()
        saved = self.manager.get_task_by_id(task.id)

        self.assertIsNotNone(saved)
        self.assertEqual(saved.id, task.id)
        self.assertEqual(saved.title, task.title)

    def test_06_assign_task(self):
        task = self.create_sample_task()
        task.assignee = "Ahmed"

        self.manager.update_task(task)

        saved = self.manager.get_task_by_id(task.id)
        self.assertEqual(saved.assignee, "Ahmed")

    def test_07_reassign_task(self):
        task = self.create_sample_task()

        task.assignee = "Ahmed"
        self.manager.update_task(task)

        task.assignee = "Ali"
        self.manager.update_task(task)

        saved = self.manager.get_task_by_id(task.id)
        self.assertEqual(saved.assignee, "Ali")

    def test_08_change_priority(self):
        task = self.create_sample_task()

        for priority in ("Low", "Medium", "High"):
            task.priority = priority
            self.manager.update_task(task)

            saved = self.manager.get_task_by_id(task.id)
            self.assertEqual(saved.priority, priority)

    def test_09_change_status(self):
        task = self.create_sample_task()

        for status in ("In Progress", "Completed", "Open"):
            task.status = status
            self.manager.update_task(task)

            saved = self.manager.get_task_by_id(task.id)
            self.assertEqual(saved.status, status)

    def test_10_edit_task(self):
        task = self.create_sample_task()
        original_timestamp = task.created_at

        task.title = "Updated Task"
        task.description = "Updated description"

        self.manager.update_task(task)

        saved = self.manager.get_task_by_id(task.id)

        self.assertEqual(saved.title, "Updated Task")
        self.assertEqual(saved.description, "Updated description")
        self.assertEqual(saved.created_at, original_timestamp)

    def test_11_delete_task(self):
        task = self.create_sample_task()
        self.manager.delete_task(task.id)

        self.assertIsNone(
            self.manager.get_task_by_id(task.id)
        )

    def test_12_delete_confirmation(self):
        task = self.create_sample_task()

        with patch("main.TaskManager", return_value=self.manager):
            cli = CLI()

        with redirect_stdout(StringIO()):
            with patch("builtins.input", side_effect=[str(task.id), "n"]):
                cli.delete_task()

            self.assertIsNotNone(
                self.manager.get_task_by_id(task.id)
            )

            with patch("builtins.input", side_effect=[str(task.id), "y"]):
                cli.delete_task()

            self.assertIsNone(
                self.manager.get_task_by_id(task.id)
            )

    # Negative tests

    def test_13_empty_title(self):
        with self.assertRaises(ValueError):
            self.manager.add_task(Task(""))

    def test_14_whitespace_title(self):
        with self.assertRaises(ValueError):
            self.manager.add_task(Task("   "))

    def test_15_invalid_priority(self):
        with self.assertRaises(ValueError):
            self.manager.add_task(
                Task("Test", priority="Invalid")
            )

    def test_16_invalid_status(self):
        with self.assertRaises(ValueError):
            self.manager.add_task(
                Task("Test", status="Invalid")
            )

    def test_17_nonexistent_task(self):
        self.assertIsNone(
            self.manager.get_task_by_id(99999)
        )

    def test_18_update_nonexistent_task(self):
        task = Task("Test", id=99999)

        with self.assertRaises(ValueError):
            self.manager.update_task(task)

    def test_19_delete_nonexistent_task(self):
        with self.assertRaises(ValueError):
            self.manager.delete_task(99999)

    def test_20_invalid_update(self):
        task = self.create_sample_task()
        task.status = "Invalid"

        with self.assertRaises(ValueError):
            self.manager.update_task(task)

        saved = self.manager.get_task_by_id(task.id)
        self.assertEqual(saved.status, "Open")

    # Non-functional tests

    def test_21_database_persistence(self):
        task = self.create_sample_task()

        new_manager = TaskManager(self.db_path)
        saved = new_manager.get_task_by_id(task.id)

        self.assertIsNotNone(saved)
        self.assertEqual(saved.title, task.title)

    def test_22_performance_and_capacity(self):
        for i in range(1000):
            self.manager.add_task(Task(f"Task {i + 1}"))

        start = perf_counter()
        tasks = self.manager.get_all_tasks()
        elapsed = perf_counter() - start

        print(f"\nRetrieved {len(tasks)} tasks in {elapsed:.4f} seconds.")

        self.assertEqual(len(tasks), 1000)
        self.assertLess(elapsed, 2.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
