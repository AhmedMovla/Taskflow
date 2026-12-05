# TaskFlow — Software Requirements Specification

## 1. Introduction

TaskFlow is a small team task management system developed using Python and SQLite. The purpose of the application is to help users create, organize, assign, and track tasks through a simple command-line interface.

The project is developed as an individual Software Engineering assignment, with an emphasis on applying software engineering principles throughout the development process.

## 2. Project Scope

The system provides basic task management functionality, including task creation, assignment, priority management, status tracking, editing, and deletion.

TaskFlow operates locally on a computer and stores its information in an SQLite database.

The project does not include user authentication, online synchronization, notifications, or advanced search and filtering functionality.

### 2.1 Intended Users

The application is intended for small teams or individuals who need a simple way to organize and monitor tasks.

### 2.2 Stakeholders

| Stakeholder | Role | Expectations |
|---|---|---|
| Individual user | Operates the application | Simple and reliable task management |
| Team leader | Organizes and assigns tasks | Clear assignment, priority, and status information |
| Team member | Receives assigned tasks | Accurate task descriptions and responsibilities |
| Developer | Develops and maintains the application | Maintainable code and consistent documentation |
| Project evaluator | Evaluates the software engineering project | Traceable requirements, consistent models, and reliable testing evidence |

Team members are represented by their names rather than individual system accounts.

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

### 3.1 Acceptance Criteria

| Requirement | Acceptance Criteria |
|---|---|
| FR-01 | A task with a valid title is successfully created. Description and assignee may be omitted. Empty or whitespace-only titles are rejected. New tasks have Medium priority and Open status by default. |
| FR-02 | Each successfully created task receives a unique integer identifier and an automatically generated creation timestamp. |
| FR-03 | Selecting the task listing operation displays all existing tasks. An empty database is handled without an application failure. |
| FR-04 | Providing a valid task ID displays the corresponding task information. A nonexistent ID produces an appropriate error message. |
| FR-05 | Providing an existing task ID and an assignee name updates the task's assignment. |
| FR-06 | An assigned task can be reassigned, and its previous assignee is replaced by the new assignee. |
| FR-07 | Low, Medium, and High are accepted as priority values. Invalid priority values are rejected. |
| FR-08 | Open, In Progress, and Completed are accepted as status values. Invalid status values are rejected. Tasks may transition between any valid statuses. |
| FR-09 | The title and description of an existing task can be modified without changing its unique ID or creation timestamp. Invalid titles are rejected. |
| FR-10 | A task is removed only after deletion is confirmed. Cancelling the operation leaves the task unchanged. |

### 3.2 Business Rules

- Each task must have a unique identifier.
- Each task must have a non-empty title.
- Task descriptions and assignees are optional.
- Newly created tasks have Medium priority by default.
- Newly created tasks have Open status by default.
- Creation timestamps are generated automatically.
- Tasks may be reassigned.
- Tasks may transition freely between valid statuses.
- Task deletion requires user confirmation.

## 4. Non-Functional Requirements

| ID | Requirement | Acceptance Criteria / Measurement | Priority |
|---|---|---|---|
| NFR-01 | The system shall display the task list within 2 seconds under normal operating conditions. | Measure the elapsed time from requesting the list until all tasks are displayed, using a database containing up to 1,000 tasks. | Should |
| NFR-02 | The system shall support storing at least 1,000 tasks. | Successfully store and retrieve 1,000 task records without data loss or application failure. | Must |
| NFR-03 | The system shall preserve task information after the application is closed and restarted. | Create a task, close and reopen the application, and verify that its stored attributes remain unchanged. | Must |
| NFR-04 | The system shall operate without requiring an internet connection. | Execute all core task management operations with network connectivity disabled. | Must |
| NFR-05 | The system shall reject invalid priority and status values. | Submit unsupported priority and status values and verify that they are rejected without corrupting stored data. | Must |
| NFR-06 | The system shall display understandable error messages when users provide invalid input. | Submit invalid menu selections, task identifiers, titles, priorities, and statuses. Verify that an appropriate message is displayed and the application remains operational. | Must |

## 5. MoSCoW Prioritization

Requirements are prioritized using the MoSCoW method to establish a manageable project scope.

### Must Have

- Task creation and automatic identification.
- Task listing and individual task retrieval.
- Task assignment and reassignment.
- Priority and status management.
- Task deletion with confirmation.
- Persistent data storage.
- Storage capacity of at least 1,000 tasks.
- Offline operation.
- Input validation and error handling.

Related requirements: FR-01 through FR-08, FR-10, and NFR-02 through NFR-06.

### Should Have

- Editing task titles and descriptions.
- Task list response time within 2 seconds.

Related requirements: FR-09 and NFR-01.

### Could Have

| ID | Potential Requirement | Priority |
|---|---|---|
| EXT-01 | Search tasks by title or description. | Could |
| EXT-02 | Filter tasks by priority, status, or assignee. | Could |

These extensions are not implemented in the current version.

### Won't Have

| ID | Excluded Requirement | Priority |
|---|---|---|
| EXT-03 | User authentication and account management. | Won't |
| EXT-04 | Online synchronization and remote collaboration. | Won't |
| EXT-05 | Automatic notifications and reminders. | Won't |
| EXT-06 | Graphical user interface. | Won't |

These features are excluded from the current project scope to avoid unnecessary implementation complexity.

## 6. Assumptions and Constraints

### 6.1 Assumptions

| Assumption | Justification |
|---|---|
| The application is operated by one person at a time. | Avoids concurrency and multi-user management complexity. |
| Users interact through a command-line interface. | Allows development to focus on functionality and software engineering practices. |
| Individual user accounts are not required. | Authentication is unnecessary for the intended local operating environment. |
| Assignees are stored as names. | Supports task assignment without requiring a separate user management system. |
| Users have basic command-line knowledge. | Reduces the need for a graphical interface. |
| Tasks may transition between any valid statuses. | Provides flexibility when correcting or reopening tasks. |

### 6.2 Constraints

- The application is developed using Python.
- SQLite is used as the database management system.
- The application operates locally without requiring an internet connection.
- Development is limited by the time available for the individual project.
- The application does not provide a graphical user interface.
- The application does not require third-party packages for normal operation.

## 7. Open Issues

### 7.1 Resolved Issues

| Issue | Resolution |
|---|---|
| Command-line menu structure | A numbered menu provides access to task management operations. |
| Timestamp storage format | Creation timestamps are stored using ISO 8601 format. |
| Timestamp display format | Timestamps are formatted for improved readability in the CLI. |
| Input validation | Validation is implemented through application logic and database constraints. |
| Task modification structure | A shared update operation is used to reduce duplicated business logic. |

### 7.2 Remaining Issues and Limitations

- Automated database backup and recovery are outside the current scope.
- Concurrent access by multiple users is not supported as a project requirement.
- Advanced searching and filtering are reserved for future development.
- The existing performance test measures task retrieval time rather than complete CLI rendering time. Full verification of NFR-01 remains outstanding.

## Appendix A — Existing System Analysis

### A.1 Trello

Trello is a task and project management application that organizes work using boards, lists, and cards. Cards can contain descriptions, assigned members, labels, and other task-related information.

Relevant features:

- Task creation and modification.
- Assignment of responsibilities.
- Visual organization of workflow stages.
- Task categorization.

Lessons applicable to TaskFlow:

- Tasks should have clear titles and optional descriptions.
- Task assignment should be simple.
- Workflow states should be easy to understand.
- Basic task management can be separated from advanced collaboration features.

TaskFlow adopts similar fundamental task management concepts without implementing Trello's graphical boards or online collaboration functionality.

Reference: https://trello.com/

### A.2 Jira

Jira is an issue and project tracking application commonly used by software development teams. It supports issue identifiers, assignments, priorities, workflow statuses, and configurable project management processes.

Relevant features:

- Unique issue identifiers.
- Issue assignment and reassignment.
- Priority management.
- Workflow status tracking.
- Issue modification and management.

Lessons applicable to TaskFlow:

- Unique identifiers simplify task retrieval and management.
- Priorities and statuses should use clearly defined values.
- Task reassignment should be supported.
- Workflow information should remain consistent throughout the application.

TaskFlow adopts these basic issue-tracking concepts while avoiding complex workflows, permissions, integrations, and administrative configuration.

Reference: https://www.atlassian.com/software/jira

### A.3 System Comparison

| Feature | Trello | Jira | TaskFlow |
|---|---|---|---|
| Task creation | Supported | Supported | Supported |
| Task assignment | Supported | Supported | Supported |
| Priority management | Labels or custom fields | Supported | Supported |
| Status tracking | List-based workflow | Configurable workflow | Three predefined statuses |
| Graphical interface | Supported | Supported | Not supported |
| Online collaboration | Supported | Supported | Not supported |
| Local standalone operation | Not its primary model | Not its primary model | Supported |
| Workflow complexity | Flexible | Highly configurable | Simple |

### A.4 Analysis Conclusion

Trello and Jira demonstrate the importance of clear task identification, assignment, prioritization, and progress tracking.

TaskFlow focuses on these essential concepts while deliberately excluding advanced functionality. This approach reduces development complexity and allows greater attention to requirements consistency, software design, implementation quality, and testing.

The comparison is based on publicly described product functionality rather than hands-on comparative testing.