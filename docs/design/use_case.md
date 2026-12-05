# TaskFlow — Use-Case Descriptions

## UC-01 — Create Task

**Actor:** User

**Preconditions:** The application is running and the database is available.

**Main Flow:**
1. The user selects Create Task.
2. The user enters a task title and optionally a description, assignee, and priority.
3. The system validates the input.
4. The system generates a unique ID and creation timestamp.
5. The system sets the initial status to Open.
6. The system saves the task and displays a confirmation message.

**Alternative Flow:**
- If the title is empty, the system rejects the input.
- If no priority is specified, the system uses Medium.
- If no assignee is specified, the task remains unassigned.
- If the priority is invalid, the system rejects the input.

**Postconditions:** A valid task is stored in the database.

**Related Requirements:** FR-01, FR-02.

## UC-04 — Assign Task

**Actor:** User

**Preconditions:** The task exists in the database.

**Main Flow:**
1. The user selects the task assignment option.
2. The user enters the task ID.
3. The user enters the assignee's name.
4. The system validates the input.
5. The system updates the task and displays a confirmation message.

**Alternative Flow:**
- If the task ID does not exist, the system displays an error.
- If the assignee's name is empty, the system rejects the input.
- If the task already has an assignee, the new assignee replaces the previous one.

**Postconditions:** The task is assigned or reassigned successfully.

**Related Requirements:** FR-05, FR-06.

## UC-06 — Change Priority

**Actor:** User

**Preconditions:** The task exists in the database.

**Main Flow:**
1. The user selects Change Priority.
2. The user enters a task title and optionally a description.
3. The user selects Low, Medium, or High.
4. The system validates the selected priority.
5. The system updates the task and displays a confirmation message.

**Alternative Flow:**
- If the task does not exist, the system displays an error.
- If the priority is invalid, the system rejects the input.

**Postconditions:** The task's priority is updated.

**Related Requirements:** FR-07.

## UC-07 — Change Status

**Actor:** User

**Preconditions:** The task exists in the database.

**Main Flow:**
1. The user selects Change Status.
2. The user enters the task ID.
3. The user selects Open, In Progress, or Completed.
4. The system validates the selected status.
5. The system updates the task and displays a confirmation message.

**Alternative Flow:**
- If the task does not exist, the system displays an error.
- If the status is invalid, the system rejects the input.

**Postconditions:** The task's status is updated.

**Related Requirements:** FR-08.

## UC-09 — Delete Task

**Actor:** User

**Preconditions:** The task exists in the database.

**Main Flow:**
1. The user selects Delete Task.
2. The user enters the task ID.
3. The system requests confirmation.
4. The user confirms the deletion.
5. The system removes the task from the database.
6. The system displays a confirmation message.

**Alternative Flow:**
- If the task does not exist, the system displays an error.
- If the user declines confirmation, the operation is cancelled.

**Postconditions:** The task is permanently removed if deletion is confirmed. Otherwise, it remains unchanged.

**Related Requirements:** FR-10.

## Use Case Diagram

![Use Case Diagram](../diagrams/use_case.png)

The diagram illustrates the interactions between the
user and TaskFlow. It defines the system boundary
and identifies the nine supported use cases.