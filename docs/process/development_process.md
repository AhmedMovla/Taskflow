# TaskFlow — Software Development Process

## 1. Introduction

This document describes the development process, project management activities, version control practices, change management, and code review activities performed during the development of TaskFlow.

The project was developed individually as a Software Engineering assignment using Python, SQLite, Visual Studio Code, Git, and GitHub.

## 2. Development Methodology

TaskFlow was developed using an iterative and incremental development approach.

Development was divided into several activities:

1. Project scope definition.
2. Requirements specification.
3. Software modeling and design.
4. Database implementation.
5. Business logic implementation.
6. Command-line interface implementation.
7. Functional and non-functional testing.
8. Documentation refinement.
9. Final verification and submission.

Requirements and design documentation were refined during implementation when technical decisions or inconsistencies were identified.

## 3. Project Task List

The following task list retrospectively summarizes the development activities and their completion status.

| Task ID | Development Activity | Status |
|---|---|---|
| DEV-01 | Define project scope | Completed |
| DEV-02 | Identify functional requirements | Completed |
| DEV-03 | Identify non-functional requirements | Completed |
| DEV-04 | Apply MoSCoW prioritization | Completed |
| DEV-05 | Define use cases | Completed |
| DEV-06 | Create domain model | Completed |
| DEV-07 | Create state machine diagram | Completed |
| DEV-08 | Create conceptual and logical ERDs | Completed |
| DEV-09 | Create design class diagram | Completed |
| DEV-10 | Create sequence diagrams | Completed |
| DEV-11 | Define software architecture | Completed |
| DEV-12 | Implement Task model | Completed |
| DEV-13 | Implement SQLite database | Completed |
| DEV-14 | Implement TaskManager | Completed |
| DEV-15 | Implement command-line interface | Completed |
| DEV-16 | Perform manual testing | Completed |
| DEV-17 | Implement automated tests | Completed |
| DEV-18 | Perform persistence and capacity testing | Completed |
| DEV-19 | Generate code coverage report | Completed |
| DEV-20 | Complete requirements traceability matrix | Completed |
| DEV-21 | Complete reflection document | Completed |
| DEV-22 | Prepare README documentation | Completed |
| DEV-23 | Review assignment deliverables | Completed |
| DEV-24 | Complete process documentation | Completed |
| DEV-25 | Perform final repository verification | In Progress |
| DEV-26 | Submit final repository | Pending |

This task list represents the actual development activities rather than a task board maintained continuously from the beginning of the project.

## 4. Version Control

### 4.1 Version Control Tools

Git was used for local version control, and GitHub was used for remote repository hosting.

Repository:

https://github.com/AhmedMovla/Taskflow

Version control supports:

- Tracking source code modifications.
- Maintaining documentation revisions.
- Preserving project history.
- Separating development activities through branches.
- Providing access to the final project deliverables.

### 4.2 Branching Strategy

| Branch | Purpose |
|---|---|
| Primary branch | Contains the main project implementation and documentation |
| docs/submission-completion | Contains final documentation improvements and submission preparation |

The documentation branch was created during the final project refinement stage to separate submission-related changes from the existing project version.

### 4.3 Commit Strategy

Changes are grouped into meaningful development activities where practical.

Examples of commit categories include:

- Application implementation.
- Requirements and design documentation.
- Automated testing.
- Documentation corrections.
- Final submission preparation.

Earlier development activities were not consistently divided into small commits. More frequent and focused commits would improve the visibility of development progress in future projects.

## 5. Change Management

Changes identified during implementation were evaluated according to their effects on requirements, software design, implementation, and testing.

The following changes were internally identified during development rather than externally requested by a customer.

### 5.1 Change Request CR-01 — Shared Task Update Operation

| Property | Description |
|---|---|
| Change ID | CR-01 |
| Change Type | Internal design improvement |
| Priority | Medium |
| Status | Implemented |

**Description**

Task modification operations were consolidated into a shared update operation within the TaskManager component.

**Reason**

Assignment, reassignment, priority changes, status changes, and task editing involve similar database update operations. A shared implementation reduces duplicated logic and improves maintainability.

**Impact Analysis**

| Artifact | Impact |
|---|---|
| Requirements | FR-05 through FR-09 remain unchanged |
| Use cases | Existing user-facing operations remain unchanged |
| Class diagram | Updated to represent the shared update operation |
| Implementation | TaskManager and CLI modification operations |
| Testing | Assignment, reassignment, priority, status, editing, and invalid update tests |
| Traceability | Implementation mappings reference the shared operation |

**Resolution**

The shared update operation was implemented, and relevant design and traceability documentation was aligned with the implementation.

### 5.2 Change Request CR-02 — Timestamp Readability

| Property | Description |
|---|---|
| Change ID | CR-02 |
| Change Type | Usability improvement |
| Priority | Low |
| Status | Implemented |

**Description**

Task creation timestamps are formatted into a more readable representation when displayed through the command-line interface.

**Reason**

Raw ISO-formatted timestamps are suitable for storage but are less convenient for users reading task information.

**Impact Analysis**

| Artifact | Impact |
|---|---|
| Requirements | FR-02 remains unchanged |
| Design | Timestamp storage and presentation responsibilities remain separated |
| Implementation | CLI timestamp formatting |
| Database | Existing timestamp storage format remains unchanged |
| Testing | Manual inspection of displayed task information |

**Resolution**

Timestamp presentation was improved without changing the underlying database structure.

### 5.3 Change Request CR-03 — Documentation Completion

| Property | Description |
|---|---|
| Change ID | CR-03 |
| Change Type | Documentation improvement |
| Priority | High |
| Status | Implemented |

**Description**

Additional documentation requirements were identified during the final review of the assignment specification.

**Reason**

The initial documentation did not fully address all required software engineering deliverables.

**Impact Analysis**

| Artifact | Impact |
|---|---|
| Requirements specification | Added stakeholders, acceptance criteria, and existing-system analysis |
| Design documentation | Added missing use case diagram |
| Testing documentation | Added test plan, testing techniques, coverage analysis, and defect log |
| Traceability matrix | Added use case, design, implementation, and test mappings |
| Process documentation | Added development workflow, change management, and review checklist |
| Application implementation | No additional functional changes required |

**Resolution**

The missing documentation sections were completed during the final project refinement stage.

## 6. Self-Code-Review Checklist

The following checklist summarizes the development and review activities.

| Review Item | Result | Notes |
|---|---|---|
| Separation of responsibilities | Pass | CLI, business logic, task model, and database modules are separated |
| Meaningful class and method names | Pass | Names reflect their intended responsibilities |
| Consistent source code organization | Pass | Application modules are stored in the src directory |
| Input validation | Pass | Invalid titles, priorities, and statuses are rejected in tested scenarios |
| Database constraints | Pass | Constraints enforce required data integrity rules |
| Parameterized SQL queries | Pass | SQL parameters are used for application data |
| Database connection management | Pass | Explicit connection cleanup is implemented |
| Error handling | Pass | Tested invalid operations are handled without application failure |
| Reduction of duplicated logic | Pass | Shared task update operation is implemented |
| Data persistence | Pass | Automated persistence test passed |
| Automated testing | Pass | All 22 automated tests passed |
| Code coverage measurement | Pass | Coverage report generated |
| Automated coverage completeness | Needs improvement | Overall statement coverage is 44% |
| Performance verification | Partial | Retrieval time measured; full CLI display time not measured |
| Cross-platform compatibility | Not evaluated | Testing performed on Windows 11 |
| Concurrent access | Not evaluated | Outside current project scope |
| Requirements traceability | Pass | All in-scope requirements have documented traceability links |
| Documentation consistency | Reviewed | Documentation refined during final project preparation |
| Final repository contents | Pending | Final repository verification required before submission |

The checklist distinguishes completed checks from areas requiring additional evaluation.

## 7. Automated Test Execution

The automated test suite provides a single-command verification procedure.

From the project root, execute:

```bash
python tests/test_task_manager.py
```

The test suite automatically evaluates functional operations, invalid inputs, database persistence, and storage capacity.

Recorded results:

| Metric | Result |
|---|---|
| Automated tests | 22 |
| Passed | 22 |
| Failed | 0 |
| Success rate | 100% |
| Execution time | 3.911 seconds |
| Statement coverage | 44% |

Code coverage can be measured using:

```bash
python -m pip install coverage
python -m coverage run --source=src tests/test_task_manager.py
python -m coverage report -m
```

A hosted continuous integration pipeline was not configured. Instead, the project provides a locally executable automated test suite.

## 8. Risk Management

| Risk ID | Risk | Impact | Mitigation |
|---|---|---|---|
| R-01 | Limited development time | High | Prioritize essential requirements using MoSCoW |
| R-02 | Documentation and implementation inconsistencies | High | Review design models and maintain traceability |
| R-03 | Invalid application data | Medium | Apply input validation and database constraints |
| R-04 | Accidental modification of application data during testing | Medium | Use temporary test databases |
| R-05 | Insufficient automated coverage | Medium | Complement automated tests with manual system testing and document limitations |
| R-06 | Missing assignment deliverables | High | Review the assignment specification before submission |
| R-07 | Loss of project source code | High | Maintain a remote GitHub repository |

## 9. Process Limitations and Future Improvements

Several improvements were identified during the development process:

- Establish a detailed task board before implementation.
- Review all assignment requirements at the beginning of the project.
- Create smaller and more frequent Git commits.
- Use separate branches earlier in development.
- Maintain documentation alongside implementation changes.
- Increase automated test coverage.
- Introduce continuous integration.
- Perform more comprehensive performance and compatibility testing.

These improvements would reduce late-stage rework and provide stronger evidence of a structured software engineering process.

## 10. Conclusion

TaskFlow was developed using an iterative approach supported by requirements specification, software modeling, implementation, automated testing, manual testing, version control, and requirements traceability.

The development process demonstrated the importance of maintaining consistency between software engineering artifacts and the actual application.

Although limitations remain in automated coverage and early project management practices, the completed development activities provide a foundation for maintaining and extending the application.