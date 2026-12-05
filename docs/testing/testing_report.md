# TaskFlow — Software Testing Report

## 1. Introduction

This document presents the testing plan, methodology, execution results, code coverage, and identified defects for the TaskFlow task management application.

The purpose of testing is to verify that the application meets its functional and non-functional requirements, handles invalid inputs correctly, and operates reliably.

## 2. Testing Environment

| Component | Specification |
|---|---|
| Operating System | Windows 11 |
| Programming Language | Python 3.15.2 |
| Database | SQLite |
| Testing Framework | Python unittest |
| Coverage Tool | Coverage.py |
| Interface | Command-Line Interface (CLI) |
| Development Environment | Visual Studio Code |
| Testing Date | 05-12-2026 |

## 3. Test Plan

### 3.1 Testing Objectives

- Verify the implementation of functional requirements.
- Evaluate compliance with non-functional requirements.
- Verify input validation and error handling.
- Verify database integrity and persistence.
- Evaluate application performance and storage capacity.
- Identify defects and document their resolution.
- Measure automated statement coverage.

### 3.2 Testing Scope

Testing covers task creation, retrieval, assignment, reassignment, priority management, status management, editing, deletion, input validation, database persistence, and retrieval performance.

Authentication, online synchronization, graphical interfaces, and concurrent multi-user operation are outside the testing scope.

### 3.3 Testing Levels

| Level | Description | Tool |
|---|---|---|
| Unit testing | Verification of individual application operations and validation rules | unittest |
| Integration testing | Verification of interactions between TaskManager, Task, and Database components | unittest and SQLite |
| System testing | Verification of complete application workflows through the CLI | Manual execution |
| Non-functional testing | Evaluation of capacity, persistence, offline operation, and performance | unittest and manual execution |
| Coverage analysis | Measurement of statements executed during automated testing | Coverage.py |

The automated suite combines individual operation testing with database-backed integration testing.

### 3.4 Entry Criteria

Testing can begin when:

- Core application modules are implemented.
- Functional requirements are defined.
- The Python environment is operational.
- The SQLite database can be initialized.
- Test cases and expected outcomes are defined.

### 3.5 Exit Criteria

Testing is considered sufficient for submission when:

- All automated test cases have been executed.
- No automated test failures or errors remain unresolved.
- Core task management workflows have been manually evaluated.
- Identified defects and testing limitations are documented.
- A code coverage report has been generated.
- Unverified or partially verified requirements are identified.

No minimum automated coverage percentage was established for this project.

### 3.6 Test Data Management

Automated tests use temporary databases to prevent changes to actual application data and reduce dependencies between test executions.

Test data includes valid tasks, invalid input values, nonexistent task identifiers, and a dataset containing 1,000 tasks.

## 4. Testing Methodology

The following testing methods were used:

- Smoke testing.
- Functional testing.
- Negative testing.
- Performance testing.
- Database persistence testing.
- Manual interface testing.

### 4.1 Test Design Techniques

#### Equivalence Partitioning

Input values are divided into valid and invalid categories.

| Input | Valid Partition | Invalid Partition | Related Tests |
|---|---|---|---|
| Task title | Non-empty text | Empty or whitespace-only text | TC-01, TC-13, TC-14 |
| Priority | Low, Medium, High | Unsupported priority values | TC-08, TC-15 |
| Status | Open, In Progress, Completed | Unsupported status values | TC-09, TC-16 |
| Task ID | Existing identifier | Nonexistent identifier | TC-05, TC-17, TC-18, TC-19 |

#### Boundary Value Analysis

Boundary testing focuses on minimum input validity and the specified storage capacity.

| Boundary | Expected Behavior | Related Tests |
|---|---|---|
| Empty title | Rejected | TC-13 |
| Whitespace-only title | Rejected | TC-14 |
| Non-empty title | Accepted | TC-01 |
| 1,000 stored tasks | Successfully stored and retrieved | TC-22 |

These tests provide partial boundary coverage. Additional tests around the exact capacity target and minimum valid title length could improve boundary analysis.

#### Decision Table Testing

The following decision table describes expected deletion behavior.

| Task Exists | Deletion Confirmed | Expected Action |
|---|---|---|
| Yes | Yes | Delete task |
| Yes | No | Preserve task |
| No | Yes | Reject operation |
| No | No | No deletion |

Related tests: TC-11, TC-12, TC-19, and MT-08.

The table describes the intended decision rules. Complete independent testing of every combination has not been established.

#### State Transition Testing

TaskFlow supports three task statuses: Open, In Progress, and Completed.

| Current Status | Requested Status | Expected Result |
|---|---|---|
| Open | In Progress | Accepted |
| Open | Completed | Accepted |
| In Progress | Open | Accepted |
| In Progress | Completed | Accepted |
| Completed | Open | Accepted |
| Completed | In Progress | Accepted |
| Any valid status | Invalid status | Rejected |

Related tests: TC-09, TC-16, and MT-06.

The status update and invalid status tests provide partial coverage of the transition model. Exhaustive testing of every possible transition was not established.

#### Use Case Testing

Manual system testing evaluates the application's task management use cases through the CLI.

Related tests: MT-01 through MT-08.

## 5. Functional Testing

| Test ID | Requirement | Input / Operation | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| TC-01 | FR-01 | Create task with valid title | Task is saved | Task saved successfully | PASS |
| TC-02 | FR-01 | Create task using default values | Medium priority and Open status | Correct defaults assigned | PASS |
| TC-03 | FR-02 | Create tasks | Unique IDs and creation timestamps | ID and timestamp assertions passed | PASS |
| TC-04 | FR-03 | Request existing task list | All stored tasks retrieved | Tasks retrieved successfully | PASS |
| TC-05 | FR-04 | Retrieve existing task ID | Correct task returned | Correct task retrieved | PASS |
| TC-06 | FR-05 | Assign task to a person | Assignee saved | Assignment saved | PASS |
| TC-07 | FR-06 | Replace existing assignee | New assignee saved | Assignee updated | PASS |
| TC-08 | FR-07 | Change to valid priority | Priority updated | Priority updated | PASS |
| TC-09 | FR-08 | Change to valid status | Status updated | Status updated | PASS |
| TC-10 | FR-09 | Modify task title and description | Task details updated | Changes saved | PASS |
| TC-11 | FR-10 | Delete existing task | Task removed | Task removed | PASS |
| TC-12 | FR-10 | Evaluate deletion confirmation | Confirmation behavior respected | Test assertions passed | PASS |

All 12 automated functional tests passed successfully.

## 6. Negative Testing

Negative testing verifies that the application handles invalid data and operations correctly.

| Test ID | Requirement | Input / Operation | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| TC-13 | FR-01 | Empty title | Input rejected | Input rejected | PASS |
| TC-14 | FR-01 | Whitespace-only title | Input rejected | Input rejected | PASS |
| TC-15 | FR-07, NFR-05 | Unsupported priority | Input rejected | Input rejected | PASS |
| TC-16 | FR-08, NFR-05 | Unsupported status | Input rejected | Input rejected | PASS |
| TC-17 | FR-04 | Retrieve nonexistent task ID | No task returned | No task returned | PASS |
| TC-18 | FR-05–FR-09 | Update nonexistent task | Operation rejected | Operation rejected | PASS |
| TC-19 | FR-10 | Delete nonexistent task | Operation rejected | Operation rejected | PASS |
| TC-20 | FR-09 | Submit invalid task update | Invalid changes rejected | Changes rejected | PASS |

All 8 automated negative tests passed successfully.

## 7. Non-Functional Testing

### 7.1 Database Persistence

Test ID: TC-21

Requirement: NFR-03

A task was created and saved to the database. A new TaskManager instance was then initialized using the same database.

Expected result: Previously stored task information remains available.

Actual result: The task was successfully retrieved.

Test result: PASS.

This test verifies persistence across TaskManager instances. It does not independently establish persistence across a complete operating system restart.

### 7.2 Performance and Capacity

Test ID: TC-22

Requirements: NFR-01 and NFR-02

The application was evaluated using a database containing 1,000 tasks.

| Metric | Required | Actual | Result |
|---|---|---|---|
| Storage capacity | At least 1,000 tasks | 1,000 tasks | PASS |
| Retrieval time | Within the 2-second response target | 0.0054 seconds | PASS |
| Complete CLI display time | Within 2 seconds | Not measured | PARTIAL |

The application retrieved 1,000 tasks in 5.4 milliseconds.

The measurement includes database retrieval and Task object creation but excludes terminal rendering.

NFR-02 is verified by the capacity test. NFR-01 remains partially verified because the complete CLI display time was not measured.

### 7.3 Offline Operation

Requirement: NFR-04

The application uses a local SQLite database and does not require network services or external APIs for its core operations.

Offline operation is reported as successfully evaluated during manual testing.

### 7.4 Data Integrity

Requirement: NFR-05

Invalid priority and status values were submitted during automated negative testing.

Both invalid input categories were successfully rejected.

Related tests: TC-15 and TC-16.

Result: PASS.

### 7.5 Error Handling and Usability

Requirement: NFR-06

Manual testing evaluated error messages for invalid menu selections, empty titles, nonexistent task identifiers, and invalid priority or status values.

The application handled the tested invalid inputs without crashing and displayed understandable error messages.

Related tests: MT-09 through MT-12.

Result: PASS.

## 8. Manual System Testing

Manual testing was performed through the application's command-line interface.

| Test ID | Requirement | Input / Operation | Expected Result | Reported Actual Result | Status |
|---|---|---|---|---|---|
| MT-01 | FR-01, FR-02 | Create task | Task created with ID and timestamp | Task created | PASS |
| MT-02 | FR-03 | List tasks | Stored tasks displayed | Tasks displayed | PASS |
| MT-03 | FR-04 | View existing task | Task details displayed | Details displayed | PASS |
| MT-04 | FR-05, FR-06 | Assign and reassign task | Assignee updated | Assignment updated | PASS |
| MT-05 | FR-07 | Change priority | New priority displayed | Priority changed | PASS |
| MT-06 | FR-08 | Change status | New status displayed | Status changed | PASS |
| MT-07 | FR-09 | Edit task details | Updated details displayed | Details updated | PASS |
| MT-08 | FR-10 | Delete task with confirmation | Confirmation respected | Deletion workflow completed | PASS |
| MT-09 | NFR-06 | Enter invalid menu option | Error message displayed | Input handled | PASS |
| MT-10 | FR-01, NFR-06 | Enter empty title | Input rejected | Input rejected | PASS |
| MT-11 | FR-04, NFR-06 | Enter nonexistent task ID | Error message displayed | Input handled | PASS |
| MT-12 | NFR-05, NFR-06 | Enter invalid priority or status | Input rejected | Input rejected | PASS |
| MT-13 | NFR-04 | Operate without internet connection | Core operations remain available | Offline operation reported successful | PASS |

Manual testing complements automated testing by evaluating user-facing behavior that is not fully exercised by the automated suite.

## 9. Automated Test Execution

The automated test suite can be executed from the project root using:

```bash
python tests/test_task_manager.py
```

Recorded execution results:

```text
Retrieved 1000 tasks in 0.0054 seconds.
--------------------------------------------------
Ran 22 tests in 3.911s

OK
```

## 10. Code Coverage Analysis

### 10.1 Coverage Tool

Coverage.py was used to measure the percentage of source code statements executed during automated testing.

Installation:

```bash
python -m pip install coverage
```

Coverage execution:

```bash
python -m coverage run --source=src tests/test_task_manager.py
```

Coverage report generation:

```bash
python -m coverage report -m
```

### 10.2 Coverage Results

| Module | Statements | Missed | Executed | Coverage |
|---|---:|---:|---:|---:|
| database.py | 30 | 1 | 29 | 97% |
| main.py | 128 | 97 | 31 | 24% |
| task.py | 10 | 0 | 10 | 100% |
| task_manager.py | 85 | 44 | 41 | 48% |
| Total | 253 | 142 | 111 | 44% |

The complete coverage report is available in:

[Coverage Report](coverage_report.txt)

### 10.3 Coverage Interpretation

The automated test suite achieved an overall statement coverage of 44%.

The Task model achieved 100% coverage, while the Database module achieved 97% coverage. These results indicate that the automated suite exercises nearly all statements within these components.

The main.py module achieved 24% coverage because much of the interactive CLI behavior is evaluated manually rather than through automated input simulation.

The TaskManager module achieved 48% coverage, indicating that significant portions of its implementation remain unexecuted by the automated test suite.

Although all 22 automated tests passed, the coverage results demonstrate that successful test execution does not establish complete implementation coverage.

Manual testing provides additional functional evidence but is not included in the recorded automated coverage percentage.

### 10.4 Coverage Improvement Opportunities

Future testing improvements include:

- Automating CLI interactions using simulated user input.
- Increasing coverage of TaskManager operations.
- Testing additional exception-handling paths.
- Testing every supported status transition.
- Expanding boundary value tests.
- Measuring branch coverage in addition to statement coverage.

## 11. Defect Log

The following log records issues identified during development, testing, and review.

| Defect ID | Description | Severity | Discovery Method | Resolution | Status |
|---|---|---|---|---|---|
| DEF-01 | Automated test discovery failed because the test directory did not match the expected directory name. | Medium | Automated test execution | Corrected the directory structure and test execution command. | Resolved |
| DEF-02 | Database connection cleanup required improvement. | Medium | Code review | Introduced explicit connection cleanup using context management. | Resolved |
| DEF-03 | Task creation timestamps were displayed in a less readable format. | Low | Manual interface review | Introduced formatted timestamp display in the CLI. | Resolved |
| DEF-04 | Performance testing did not include complete terminal rendering time. | Low | Testing documentation review | Clarified the measurement scope and marked NFR-01 as partially verified. | Open |

DEF-04 represents a testing limitation rather than a confirmed application malfunction.

No automated test failures remained in the recorded final test execution.

## 12. Testing Summary

### 12.1 Automated Test Results

| Test Category | Total | Passed | Failed |
|---|---:|---:|---:|
| Functional testing | 12 | 12 | 0 |
| Negative testing | 8 | 8 | 0 |
| Non-functional testing | 2 | 2 | 0 |
| Total automated tests | 22 | 22 | 0 |

### 12.2 Key Metrics

| Metric | Result |
|---|---|
| Automated test success rate | 100% |
| Automated execution time | 3.911 seconds |
| Automated test failures | 0 |
| Automated test errors | 0 |
| Automated statement coverage | 44% |
| Tested database capacity | 1,000 tasks |
| Recorded retrieval time | 0.0054 seconds |
| Complete CLI display performance | Not measured |

All reported manual testing checks passed.

### 12.3 Requirement Verification Status

| Requirement Group | Verification Status |
|---|---|
| FR-01 through FR-10 | Verified through reported automated and manual tests |
| NFR-01 | Partially verified |
| NFR-02 | Verified |
| NFR-03 | Verified at TaskManager persistence level |
| NFR-04 | Reported verified through manual testing |
| NFR-05 | Verified |
| NFR-06 | Verified through reported manual testing |

## 13. Testing Evidence

Screenshots were captured during automated and manual testing to provide visual evidence of the results.

Evidence locations:

- Automated test implementation: `tests/test_task_manager.py`
- Testing screenshots: `docs/testing/screenshots/`
- Code coverage report: `docs/testing/coverage_report.txt`

The evidence includes automated test execution results, successful application operations, invalid input handling, and error messages.

## 14. Testing Limitations

Testing was performed in a single local development environment.

The following limitations were identified:

- Automated statement coverage is limited to 44%.
- Interactive CLI operations are primarily evaluated manually.
- Complete CLI rendering performance was not measured.
- Exhaustive state transition testing was not performed.
- Boundary value testing was limited.
- Concurrent access was not evaluated.
- Cross-platform compatibility was not evaluated.
- Long-term stress testing was not performed.
- Automated branch coverage was not measured.

Performance results may vary depending on hardware, operating system, and database size.

## 15. Conclusion

TaskFlow successfully passed all 22 automated tests and the reported manual testing checks.

The application demonstrated successful task management operations, input validation, database persistence, storage capacity, and retrieval performance within the tested scenarios.

Automated statement coverage reached 44%, with strong coverage of the Task and Database modules but limited coverage of the CLI and TaskManager implementation.

The testing results support the application's core functionality while identifying opportunities for additional automated testing.

Based on the completed testing activities, TaskFlow is suitable for project submission, subject to the documented testing limitations.