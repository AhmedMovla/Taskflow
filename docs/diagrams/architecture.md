# TaskFlow — System Architecture

## 1. Architecture Overview

TaskFlow follows a three-layer architecture that separates user interaction, business logic, and data access.

The application operates locally as a standalone command-line application and does not require network connectivity or an external database server.

Diagram: `../diagrams/architecture.png`

## 2. Architectural Layers

### 2.1 Presentation Layer

**Module:** `src/main.py`

Responsibilities:

- Display the command-line menu.
- Collect user input.
- Display task information.
- Display confirmation and error messages.
- Request confirmation before deleting tasks.

### 2.2 Business Logic Layer

**Module:** `src/task_manager.py`

Responsibilities:

- Represent task data.
- Validate task information.
- Apply business rules.
- Generate creation timestamps.
- Manage task creation, assignment, modification, and deletion.
- Communicate with the data access layer.

### 2.3 Data Access Layer

**Module:** `src/database.py`

Responsibilities:

- Establish SQLite database connections.
- Initialize the database schema.
- Execute parameterized SQL statements.
- Retrieve and modify stored records.
- Ensure persistent data storage.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| SQLite | Persistent data storage |
| unittest | Automated testing |
| coverage | Test coverage measurement |
| Mermaid | Software design diagrams |
| Git | Version control |
| GitHub | Repository hosting |
| Visual Studio Code | Development environment |

## 4. Data Flow

1. The user provides input through the command-line interface.
2. The presentation layer forwards the request to the business logic layer.
3. The business logic layer validates the request.
4. The data access layer executes the required database operation.
5. The result is returned to the business logic layer.
6. The presentation layer displays the result to the user.

## 5. Error Handling

Invalid user input will be handled through validation and descriptive error messages. Database constraints provide an additional level of data integrity.

Parameterized SQL statements will be used to prevent SQL injection and safely process user-provided values.

## 6. Architectural Justification

The layered architecture was selected because it provides:

- Separation of concerns.
- Improved maintainability.
- Independent component testing.
- Reduced coupling between components.
- Low implementation complexity.

More complex architectures, such as client-server and microservice architectures, were considered unnecessary due to the limited project scope and local operating environment.

## 7. Deployment

TaskFlow will run on a local computer with Python installed. SQLite is included in the Python standard library, eliminating the need for a separate database installation.

The database file will be created automatically during application initialization.