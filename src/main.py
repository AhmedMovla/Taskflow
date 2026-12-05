
from task_manager import TaskManager
from task import Task
from datetime import datetime
import sqlite3


class CLI:
    def __init__(self):
        self.manager = TaskManager()

    def format_timestamp(self, timestamp):
        return datetime.fromisoformat(timestamp).strftime(
            "%H:%M %d-%m-%Y"
        )

    def display_menu(self):
        print("\n========== TaskFlow ==========")
        print("1. Create task")
        print("2. List all tasks")
        print("3. View task")
        print("4. Assign or reassign task")
        print("5. Change priority")
        print("6. Change status")
        print("7. Edit task")
        print("8. Delete task")
        print("0. Exit")
        print("==============================")

    def run(self):
        while True:
            self.display_menu()
            choice = input("Enter your choice: ").strip()

            if choice == "0":
                print("Goodbye!")
                break

            try:
                self.handle_input(choice)
            except ValueError as error:
                print(f"Error: {error}")
            except sqlite3.Error as error:
                print(f"Database error: {error}")

    def handle_input(self, choice):
        if choice == "1":
            self.create_task()
        elif choice == "2":
            self.list_tasks()
        elif choice == "3":
            self.view_task()
        elif choice == "4":
            self.assign_task()
        elif choice == "5":
            self.change_priority()
        elif choice == "6":
            self.change_status()
        elif choice == "7":
            self.edit_task()
        elif choice == "8":
            self.delete_task()
        else:
            print("Invalid choice. Please try again.")

    def create_task(self):
        title = input("Title: ").strip()
        description = input("Description (optional): ").strip()

        task = Task(
            title=title,
            description=description or None
        )

        task_id = self.manager.add_task(task)
        print(f"Task created successfully. ID: {task_id}")

    def list_tasks(self):
        tasks = self.manager.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        print("\n========== All Tasks ==========")

        for task in tasks:
            print(
                f"ID: {task.id} | "
                f"Title: {task.title} | "
                f"Priority: {task.priority} | "
                f"Status: {task.status} | "
                f"Assignee: {task.assignee or 'Unassigned'} | "
                f"Created: {self.format_timestamp(task.created_at)}"
            )

        print(f"\nTotal tasks: {len(tasks)}")

    def get_selected_task(self):
        task_id = int(input("Enter task ID: "))
        task = self.manager.get_task_by_id(task_id)

        if task is None:
            raise ValueError("Task not found.")

        return task

    def view_task(self):
        task = self.get_selected_task()

        print("\n========== Task Details ==========")
        print(f"ID: {task.id}")
        print(f"Title: {task.title}")
        print(f"Description: {task.description or 'None'}")
        print(f"Assignee: {task.assignee or 'Unassigned'}")
        print(f"Priority: {task.priority}")
        print(f"Status: {task.status}")
        print(f"Created at: {self.format_timestamp(task.created_at)}")

    def assign_task(self):
        task = self.get_selected_task()

        assignee = input("Enter assignee name: ").strip()

        if not assignee:
            raise ValueError("Assignee name cannot be empty.")

        task.assignee = assignee
        self.manager.update_task(task)

        print("Task assigned successfully.")

    def change_priority(self):
        task = self.get_selected_task()

        print("Available priorities: Low, Medium, High")
        priority = input("Enter new priority: ").strip().title()

        task.priority = priority
        self.manager.update_task(task)

        print("Priority updated successfully.")

    def change_status(self):
        task = self.get_selected_task()

        print("Available statuses: Open, In Progress, Completed")
        status = input("Enter new status: ").strip().title()

        task.status = status
        self.manager.update_task(task)

        print("Status updated successfully.")

    def edit_task(self):
        task = self.get_selected_task()

        print(f"Current title: {task.title}")
        title = input("New title (Enter to keep): ").strip()

        print(f"Current description: {task.description or 'None'}")
        description = input(
            "New description (Enter to keep, - to clear): "
        ).strip()

        if title:
            task.title = title

        if description == "-":
            task.description = None
        elif description:
            task.description = description

        self.manager.update_task(task)

        print("Task updated successfully.")

    def delete_task(self):
        task = self.get_selected_task()

        confirmation = input(
            f"Delete '{task.title}'? (y/n): "
        ).strip().lower()

        if confirmation == "y":
            self.manager.delete_task(task.id)
            print("Task deleted successfully.")
        else:
            print("Deletion cancelled.")


if __name__ == "__main__":
    CLI().run()
