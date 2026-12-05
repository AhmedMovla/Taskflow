# TaskFlow — Task Management System

## Project Overview

TaskFlow is a lightweight, command-line task management application developed using Python and SQLite.

The project was developed as an individual Software Engineering university assignment, focusing on requirements engineering, software design, implementation, testing, and documentation.

## Features

- Create tasks with titles and optional descriptions.
- Automatically generate unique task IDs and creation timestamps.
- List all existing tasks.
- View individual task details.
- Assign and reassign tasks.
- Manage task priorities: Low, Medium, and High.
- Manage task statuses: Open, In Progress, and Completed.
- Edit task titles and descriptions.
- Delete tasks after confirmation.
- Validate user input.
- Store task information persistently.
- Operate without an internet connection.

## Technology Stack

- Python
- SQLite
- unittest
- Mermaid
- Visual Studio Code

## System Architecture

TaskFlow follows a three-layer architecture:

1. **Presentation Layer:** Command-line interface.
2. **Business Logic Layer:** Task management, data representation, and validation.
3. **Data Access Layer:** SQLite database operations.

![System Architecture](docs/diagrams/architecture.png)

## Project Structure

```text
TaskFlow/
├── data/
│   └── taskflow.db
├── docs/
│   ├── design/
│   ├── diagrams/
│   ├── requirements/
│   └── testing/
├── src/
│   ├── main.py
│   ├── task.py
│   ├── task_manager.py
│   └── database.py
├── tests/
│   └── test_task_manager.py
├── .gitignore
└── README.md
```

## Installation and Execution

### Prerequisites

- Python 3 installed on the local computer.

No external Python packages or database server installations are required.

### Running the Application

Open a terminal in the project's root directory and execute:

```bash
python src/main.py
```

The database is initialized automatically if it does not already exist.

## Application Menu

```text
1. Create task
2. List all tasks
3. View task
4. Assign or reassign task
5. Change priority
6. Change status
7. Edit task
8. Delete task
0. Exit
```

## Testing

Automated testing was implemented using Python's unittest framework.

To execute the tests, run:

```bash
python tests/test_task_manager.py
```

### Test Results

| Metric | Result |
|---|---|
| Functional tests | 12 |
| Negative tests | 8 |
| Non-functional tests | 2 |
| Total automated tests | 22 |
| Passed | 22 |
| Failed | 0 |
| Test success rate | 100% |
| Tested storage capacity | 1,000 tasks |
| Retrieval time for 1,000 tasks | 0.0054 seconds |

The measured retrieval time excludes CLI rendering time.

Manual testing was also performed to verify user interaction, invalid input handling, and offline operation.

## Project Documentation

- [Software Requirements Specification](docs/requirements/requirements.md)
- [Requirements Traceability Matrix](docs/requirements/traceability_matrix.md)
- [System Architecture](docs/diagrams/architecture.md)
- [Class Design](docs/diagrams/class_design.md)
- [Sequence Diagrams](docs/diagrams/sequence_diagrams.md)
- [State Machine](docs/diagrams/state_machine.md)
- [Testing Report](docs/testing/testing_report.md)

Additional design diagrams and testing screenshots are available in the documentation directory.

## Project Limitations

TaskFlow is designed for local, single-user operation. User authentication, online synchronization, notifications, graphical interfaces, and advanced search and filtering are outside the current project scope.

## Author

Ahmed Movla

Group: M636I

Major: Data Analytics

Individual Software Engineering Project