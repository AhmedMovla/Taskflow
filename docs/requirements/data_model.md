# TaskFlow — Task Data Model

## 1. Task Attributes

Each task in TaskFlow will contain the following attributes:

| Attribute | Data Type | Description |
|---|---|---|
| ID | Integer | Unique identifier assigned to each task |
| Title | String | Short name describing the task |
| Description | String | Additional information about the task |
| Assignee | String | Name of the person responsible for the task |
| Priority | String | Task priority: Low, Medium, or High |
| Status | String | Current task status: Open, In Progress, or Completed |
| Created At | DateTime | Date and time when the task was created |

## 2. Business Rules and Design Decisions

1. **Optional Assignment:** A task can be created without an assigned person. The assignee can be specified later.
2. **Optional Description:** A task description is not mandatory. A title is sufficient to create a task.
3. **Default Priority:** Every newly created task will have Medium priority unless another priority is explicitly selected.
4. **Initial Status:** Every newly created task will have the Open status.
5. **Automatic Timestamp:** The application will automatically generate the creation date and time when a task is created. Users cannot manually set this value.
6. **Task Reassignment:** An existing task can be reassigned to another person whenever responsibilities change.

## 3. Data Constraints

- Each task must have a unique ID.
- Each task must have a non-empty title.
- Priority must be one of the following values: Low, Medium, or High.
- Status must be one of the following values: Open, In Progress, or Completed.
- An unassigned task will have no assignee.
- The creation timestamp must be generated automatically.
