# TaskFlow — Domain and Class Design

## 1. Domain Model

The domain model represents the Task entity and its associated Priority and Status value types. Each task contains the information required for identification, assignment, prioritization, and progress tracking.

Diagram: `../diagrams/domain_model.png`

## 2. Design Class Diagram

The design class diagram represents the proposed software structure, including class attributes, methods, visibility, and dependencies.

Diagram: `../diagrams/class_diagram.png`

## 3. Class Responsibilities

| Class | Responsibility | Source File |
|---|---|---|
| Task | Represents an individual task and its attributes | task_manager.py |
| TaskManager | Handles business logic, validation, and task operations | task_manager.py |
| Database | Handles SQLite initialization, queries, and persistent storage | database.py |
| CLI | Handles user input, menu navigation, and output | main.py |

## 4. Design Principles

The system follows a layered architecture consisting of three layers:

- Presentation layer: CLI
- Business logic layer: TaskManager and Task
- Data access layer: Database

This design applies the separation of concerns principle by assigning distinct responsibilities to each component.

The Database class follows a simplified Data Access Object pattern by encapsulating database operations and separating SQL execution from business logic.

## 5. Class Visibility

- Public attributes and methods are represented by the plus (+) symbol.
- Internal attributes are represented by the minus (-) symbol.
- Python naming conventions will be used to distinguish public and internal members.

## 6. Design Justification

The proposed design reduces coupling between components, simplifies testing, and improves maintainability without introducing unnecessary architectural complexity.