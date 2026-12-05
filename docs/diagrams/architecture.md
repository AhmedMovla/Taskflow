# TaskFlow — System Architecture

## 1. Architecture Overview

TaskFlow follows a three-layer architecture that separates
user interaction, business logic, and data access.

The application operates locally as a standalone
command-line application and does not require network
connectivity or an external database server.

Diagram: `../diagrams/architecture.png`

## 2. Architectural Layers

### 2.1 Presentation Layer

**Module:** `src/main.py`

Responsibilities:

- Display the command-line menu.
- Collect and process user input.
- Create Task objects.
- Display task information.
- Format creation timestamps for display.
- Display confirmation and error messages.
- Request confirmation before deleting tasks.
- Communicate with the business logic layer.

### 2.2 Business Logic Layer

**Modules:** `src/task_manager.py`, `src/task.py`

Responsibilities:

- Represent task data through the Task class.
- Maintain task attributes and creation timestamps.
- Validate task information.
- Apply business rules.
- Manage task creation, retrieval, assignment,
  modification, and deletion.
- Provide a shared update operation for task changes.
- Communicate with the data access layer.

### 2.3 Data Access Layer

**Module:** `src/database.py`

Responsibilities:

- Establish SQLite database connections.
- Initialize the database schema.
- Execute parameterized SQL statements.
- Retrieve and modify stored records.
- Commit database transactions.
- Close database connections after operations.
- Ensure persistent data storage.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| SQLite | Persistent data storage |
| unittest | Automated testing |
| Mermaid | Software design diagrams |
| Visual Studio Code | Development environment |

## 4. Data Flow

1. The user provides input through the command-line interface.
2. The presentation layer prepares task data and forwards
   the request to the business logic layer.
3. The business logic layer performs the required
   validation and processing.
4. The data access layer executes the required database
   operation.
5. Database changes are committed when necessary,
   and the connection is closed.
6. The result is returned to the business logic layer.
7. The presentation layer displays the result to the user.

## 5. Error Handling

Invalid user input is handled through validation and
descriptive error messages.

The CLI handles validation errors and SQLite exceptions
without terminating the application during normal use.

Database constraints provide an additional level of
data integrity.

Parameterized SQL statements are used to prevent SQL
injection through user-provided values.

## 6. Architectural Justification

The layered architecture was selected because it provides:

- Separation of concerns.
- Improved maintainability.
- Independent component testing.
- Reduced coupling between components.
- Low implementation complexity.

The shared task update operation reduces code duplication
and centralizes validation.

More complex architectures, such as client-server and
microservice architectures, were considered unnecessary
due to the limited project scope and local operating
environment.

## 7. Deployment

TaskFlow runs on a local computer with Python installed.

SQLite support is included in the Python standard
library, eliminating the need for a separate database
installation.

The database directory, database file, and table are
created automatically during application initialization.

The application does not require third-party Python
packages or an internet connection to operate.