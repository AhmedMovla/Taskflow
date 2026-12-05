# TaskFlow — Software Testing Report

## 1. Introduction

This document presents the testing process and results
for the TaskFlow task management application.

The purpose of testing is to verify that the application
meets its functional and non-functional requirements,
handles invalid inputs correctly, and operates reliably.

## 2. Testing Environment

- Operating System: Windows 11
- Programming Language: Python 3.15.2
- Database: SQLite
- Testing Framework: Python unittest
- Interface: Command-Line Interface (CLI)
- Development Environment: Visual Studio Code
- Testing Date: 05-12-2026

## 3. Testing Methodology

The following testing methods were used:

- Smoke testing
- Functional testing
- Negative testing
- Performance testing
- Database persistence testing
- Manual interface testing

Automated tests were executed using temporary databases
to prevent changes to actual application data.

## 4. Functional Testing

| Test ID | Test Description | Expected Result | Result |
|---|---|---|---|
| TC-01 | Create task | Task is saved correctly | PASS |
| TC-02 | Default values | Correct default values are assigned | PASS |
| TC-03 | Unique ID and timestamp | Unique ID and valid timestamp | PASS |
| TC-04 | List tasks | All tasks are retrieved | PASS |
| TC-05 | View task | Correct task is retrieved | PASS |
| TC-06 | Assign task | Assignee is saved | PASS |
| TC-07 | Reassign task | Assignee is updated | PASS |
| TC-08 | Change priority | Priority is updated | PASS |
| TC-09 | Change status | Status is updated | PASS |
| TC-10 | Edit task | Task details are updated | PASS |
| TC-11 | Delete task | Task is removed | PASS |
| TC-12 | Delete confirmation | Deletion requires confirmation | PASS |

All 12 automated functional tests passed successfully.

## 5. Negative Testing

Negative testing verifies that the application handles
invalid data and operations correctly.

| Test ID | Test Description | Expected Result | Result |
|---|---|---|---|
| TC-13 | Empty title | Input is rejected | PASS |
| TC-14 | Whitespace-only title | Input is rejected | PASS |
| TC-15 | Invalid priority | Input is rejected | PASS |
| TC-16 | Invalid status | Input is rejected | PASS |
| TC-17 | Retrieve nonexistent task | No task is returned | PASS |
| TC-18 | Update nonexistent task | Operation is rejected | PASS |
| TC-19 | Delete nonexistent task | Operation is rejected | PASS |
| TC-20 | Invalid task update | Invalid changes are rejected | PASS |

All 8 automated negative tests passed successfully.

## 6. Non-Functional Testing


### 6.1 Database Persistence

A task was created and saved to the database.
A new TaskManager instance was then initialized using
the same database.

The task was successfully retrieved.

Result: PASS

### 6.2 Performance and Capacity

The application retrieved 1,000 tasks in 5.4 milliseconds,
successfully meeting the retrieval performance target.
Full CLI display performance was not measured.

| Metric | Required | Actual | Result |
|---|---|---|---|
| Task capacity | 1,000 tasks | 1,000 tasks | PASS |
| Retrieval time | Under 2 seconds | 0.0054 seconds | PASS |

The application retrieved 1,000 tasks in 5.4 milliseconds,
successfully meeting the performance requirement.

The measurement includes database retrieval and Task
object creation but excludes terminal rendering.

## 7. Manual Testing

Manual testing was performed through the application's
command-line interface.

| Test ID | Test Description | Result |
|---|---|---|
| MT-01 | Create a task | PASS |
| MT-02 | List all tasks | PASS |
| MT-03 | View task details | PASS |
| MT-04 | Assign and reassign tasks | PASS |
| MT-05 | Change task priority | PASS |
| MT-06 | Change task status | PASS |
| MT-07 | Edit task details | PASS |
| MT-08 | Delete task with confirmation | PASS |
| MT-09 | Enter invalid menu option | PASS |
| MT-10 | Enter empty task title | PASS |
| MT-11 | Enter nonexistent task ID | PASS |
| MT-12 | Enter invalid priority or status | PASS |
| MT-13 | Operate without internet connection | PASS |

The application handled the tested invalid inputs
without crashing and displayed understandable error
messages.

Offline testing confirmed that the application does
not require an internet connection to operate.

## 8. Automated Test Execution

The automated test suite can be executed from the
project root using the following command:

    python test/test_task_manager.py

Actual execution results:

    Retrieved 1000 tasks in 0.0054 seconds.
    --------------------------------------------------
    Ran 22 tests in 3.911s

    OK

## 9. Testing Summary

| Test Category | Total | Passed | Failed |
|---|---:|---:|---:|
| Functional testing | 12 | 12 | 0 |
| Negative testing | 8 | 8 | 0 |
| Non-functional testing | 2 | 2 | 0 |
| Total automated tests | 22 | 22 | 0 |

- Automated test success rate: 100%
- Total automated execution time: 3.911 seconds
- Automated test failures: 0
- Automated test errors: 0

All reported manual testing checks also passed.

## 10. Testing Evidence

Screenshots were captured during automated and manual
testing to provide visual evidence of the results.

The screenshots are stored in:

    docs/testing/screenshots/

The evidence includes:

- Automated test execution results
- Successful application operations
- Invalid input handling
- Error messages
- Offline application operation

## 11. Testing Limitations

Testing was performed in a single local development
environment.

Performance results may vary depending on hardware,
operating system, and database size.

Concurrent access, cross-platform compatibility,
and long-term stress testing were not evaluated.

## 12. Conclusion

TaskFlow successfully passed all 22 automated tests
and the reported manual testing checks.

The application demonstrated correct task management,
input validation, database persistence, offline
operation, and retrieval performance.

Based on the completed testing activities, TaskFlow
meets the tested requirements and is ready for final
documentation and submission.