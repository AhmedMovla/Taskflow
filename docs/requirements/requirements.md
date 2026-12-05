# TaskFlow — Software Requirements Specification

## 1. Introduction

TaskFlow is a small team task management system developed using Python and SQLite. The purpose of the application is to help users create, organize, assign, and track tasks through a simple command-line interface.

The project is developed as an individual Software Engineering assignment, with an emphasis on applying software engineering principles throughout the development process.

## 2. Project Scope

The system will provide basic task management functionality, including task creation, assignment, priority management, status tracking, editing, and deletion.

TaskFlow will operate locally on a computer and store its information in an SQLite database.

The project will not include user authentication, online synchronization, notifications, or advanced search and filtering functionality.

### 2.1 Intended Users

The application is intended for small teams or individuals who need a simple way to organize and monitor tasks.

## 3. Functional Requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | The system shall allow users to create new tasks with a title and an optional description. | Must |
| FR-02 | The system shall automatically generate a unique ID and creation timestamp for each task. | Must |
| FR-03 | The system shall display all existing tasks. | Must |
| FR-04 | The system shall allow users to view the details of an individual task. | Must |
| FR-05 | The system shall allow users to assign an existing task to a person. | Must |
| FR-06 | The system shall allow users to reassign tasks to different people. | Must |
| FR-07 | The system shall allow users to change task priority between Low, Medium, and High. | Must |
| FR-08 | The system shall allow users to change task status between Open, In Progress, and Completed. | Must |
| FR-09 | The system shall allow users to edit an existing task's title and description. | Should |
| FR-10 | The system shall allow users to delete existing tasks after confirmation. | Must |

## 4. Non-Functional Requirements

| ID | Requirement | Measurement |
|---|---|---|
| NFR-01 | The system shall display the task list within 2 seconds under normal operating conditions. | Response time |
| NFR-02 | The system shall support storing at least 1,000 tasks. | Storage capacity |
| NFR-03 | The system shall preserve task information after the application is closed and restarted. | Data persistence |
| NFR-04 | The system shall operate without requiring an internet connection. | Offline operation |
| NFR-05 | The system shall reject invalid priority and status values. | Data integrity |
| NFR-06 | The system shall display understandable error messages when users provide invalid input. | Usability |

## 5. MoSCoW Prioritization

Requirements are prioritized using the MoSCoW method.

- **Must Have:** Essential features required for the application to function, including task creation, viewing, assignment, priority management, status management, and deletion.
- **Should Have:** Important features that improve usability but are not essential to the initial application, such as editing task details.
- **Could Have:** Optional features that may be considered if development time allows, such as searching and filtering tasks.
- **Won't Have:** Features excluded from the current project scope, including user authentication, online synchronization, and notifications.

## 6. Assumptions and Constraints

### 6.1 Assumptions

- The application will primarily be used by one person at a time.
- Users will interact with the system through a command-line interface.
- Users do not need individual accounts to manage tasks.
- Task assignments will be stored as names rather than separate user accounts.
- Users will have basic knowledge of operating a command-line application.

### 6.2 Constraints

- The application will be developed using Python.
- SQLite will be used as the database management system.
- The application will operate locally without requiring an internet connection.
- Development will be limited by the time available for the individual project.
- The application will not provide a graphical user interface.

## 7. Open Issues

- The final command-line menu structure will be determined during implementation.
- The exact format of task creation timestamps will be established during development.
- Additional validation rules may be introduced if testing identifies the need for them.
- The handling of database backup and recovery is outside the initial project scope.