# TaskFlow — State Machine Design

## 1. Overview

The state machine diagram represents the lifecycle of a task within TaskFlow. Every newly created task begins in the Open state and may transition between three valid states until it is deleted.

Diagram: `../diagrams/state_machine.png`

## 2. Task States

| State | Description |
|---|---|
| Open | The task has been created but work has not started. |
| In Progress | Work on the task is currently ongoing. |
| Completed | Work on the task has been finished. |

## 3. State Transitions

| Current State | Allowed Destination States |
|---|---|
| Open | In Progress, Completed |
| In Progress | Open, Completed |
| Completed | Open, In Progress |

## 4. Transition Rules

- Every newly created task starts in the Open state.
- Users may change a task to any valid status.
- Completed tasks may be reopened.
- Selecting the current status leaves the state unchanged.
- Invalid status values are rejected.
- A task can be deleted from any state after user confirmation.
- Deleted tasks cannot be recovered through the application.

## 5. Design Justification

Flexible state transitions allow users to correct mistakes and reopen completed tasks without unnecessary restrictions.

Deletion represents the termination of the task lifecycle rather than an additional stored status.

## 6. Related Requirements

- FR-01 — Task creation
- FR-08 — Task status management
- FR-10 — Task deletion
- NFR-05 — Data integrity