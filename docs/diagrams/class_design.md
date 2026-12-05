# TaskFlow — Domain and Class Design

## 1. Domain Model

The domain model represents the Task entity and its
associated Priority and Status value types.

Each task contains seven attributes required for
identification, assignment, prioritization, and
progress tracking.

Priority and Status are implemented as validated
string values rather than separate classes.

Diagram: `../diagrams/domain_model.png`

## 2. Design Class Diagram

The design class diagram represents the implemented
software structure, including class attributes,
methods, visibility, and dependencies.

The application consists of four main classes:
Task, TaskManager, Database, and CLI.

Diagram: `../diagrams/class_diagram.png`

## 3. Class Responsibilities

| Class | Responsibility | Source File |
|---|---|---|
| Task | Represents an individual task and its attributes | task.py |
| TaskManager | Handles business logic, validation, and task operations | task_manager.py |
| Database | Handles SQLite initialization, queries, and persistent storage | database.py |
| CLI | Handles user input, menu navigation, and output formatting | main.py |

## 4. Design Principles

The system follows a layered architecture consisting
of three layers:

- Presentation layer: CLI
- Business logic layer: TaskManager and Task
- Data access layer: Database

This design applies the separation of concerns
principle by assigning distinct responsibilities
to each component.

The Database class follows a simplified Data Access
Object pattern by encapsulating database connections
and query execution.

Database connections are explicitly closed after
operations to ensure proper resource management.

## 5. Class Visibility

- Public attributes and methods are represented
  by the plus (+) symbol.
- Internal attributes are represented by the
  minus (-) symbol.
- Python naming conventions distinguish public
  and internal members.

## 6. Implementation Decisions

Assignment, reassignment, priority changes, status
changes, and task editing are handled through a
shared update_task() method in TaskManager.

This reduces code duplication and centralizes
validation and database update operations.

The CLI provides separate methods for each user
operation while reusing the shared business logic.

Task creation timestamps are stored in ISO format
and displayed using the HH:MM DD-MM-YYYY format.

## 7. Design Justification

The implemented design reduces coupling between
components, simplifies testing, and improves
maintainability without introducing unnecessary
architectural complexity.

The separation between presentation, business logic,
and data access allows individual components to be
tested independently.

The design also supports future extensions without
requiring significant changes to the existing
application structure.