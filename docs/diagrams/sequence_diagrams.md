# TaskFlow — Sequence Diagrams

## 1. Overview

Sequence diagrams describe the interactions between
the user and system components during the execution
of functional requirements.

The diagrams reflect the implemented application
structure and communication between components.

## 2. Task Creation

**Related Use Case:** UC-01

**Related Requirements:** FR-01, FR-02

**Diagram:** `../diagrams/sequence_create_task.png`

The diagram illustrates the successful creation
of a task.

The CLI collects the task title and optional
description and creates a Task object.

The TaskManager validates the task and calls the
Database component through the add_task() operation.

The Database component inserts the task into SQLite,
commits the transaction, closes the connection,
and returns the generated task identifier.

The TaskManager assigns the identifier to the Task
object and returns it to the CLI.

The CLI displays a confirmation message containing
the newly created task ID.

## 3. Task Status Modification

**Related Use Case:** UC-07

**Related Requirements:** FR-08, NFR-05, NFR-06

**Diagram:** `../diagrams/sequence_change_status.png`

The diagram illustrates the process of changing
an existing task's status, including alternative
execution paths for invalid status values and
nonexistent tasks.

The CLI requests a task ID and retrieves the
corresponding task through the get_task_by_id()
method of TaskManager.

If the task does not exist, the CLI displays
an appropriate error message.

If the task exists, the CLI requests a new status
and modifies the Task object's status attribute.

The TaskManager validates the modified task through
the shared update_task() method.

Invalid status values are rejected, and an error
message is displayed without saving invalid data.

For valid values, the Database component updates
the task in SQLite, commits the transaction,
and closes the connection.

The CLI then displays a confirmation message.

## 4. Design Justification

The interactions follow the layered architecture
defined in the class design.

- The CLI handles user interaction and output.
- The Task class represents task data.
- The TaskManager handles business logic and validation.
- The Database component handles persistent storage.

The shared update_task() method reduces code
duplication and centralizes validation and update
operations.

Explicit database connection management ensures
that connections are closed after operations.

This separation simplifies maintenance, error
handling, and automated testing.