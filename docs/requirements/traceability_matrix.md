# TaskFlow — Requirements Traceability Matrix

## 1. Overview

The Requirements Traceability Matrix (RTM) establishes relationships between software requirements, use cases, software design models, implementation components, and verification activities.

Its purpose is to ensure that requirements are consistently addressed throughout the software development lifecycle and to identify missing implementation or testing coverage.

The matrix supports both forward and backward traceability:

- Forward traceability connects requirements to design, implementation, and testing.
- Backward traceability connects test cases and implementation components to their originating requirements.

## 2. Functional Requirements Traceability

| ID | Requirement | Priority | Use Case | Design Component | Implementation | Test Cases | Result |
|---|---|---|---|---|---|---|---|
| FR-01 | Task creation | Must | UC-01 | Class diagram, domain model, creation sequence diagram | main.py, task.py, task_manager.py | TC-01, TC-02, TC-13, TC-14, MT-01, MT-10 | Pass |
| FR-02 | Unique ID and timestamp | Must | UC-01 | Class diagram, logical ERD, creation sequence diagram | task.py, database.py, task_manager.py | TC-03, MT-01 | Pass |
| FR-03 | List all tasks | Must | UC-02 | Class diagram, architecture diagram | main.py, task_manager.py, database.py | TC-04, MT-02 | Pass |
| FR-04 | View task details | Must | UC-03 | Class diagram, domain model | main.py, task_manager.py, database.py | TC-05, TC-17, MT-03, MT-11 | Pass |
| FR-05 | Task assignment | Must | UC-04 | Class diagram, domain model, logical ERD | main.py, task_manager.py, database.py | TC-06, TC-18, MT-04 | Pass |
| FR-06 | Task reassignment | Must | UC-05 | Class diagram, domain model | main.py, task_manager.py, database.py | TC-07, TC-18, MT-04 | Pass |
| FR-07 | Priority management | Must | UC-06 | Class diagram, domain model, logical ERD | main.py, task_manager.py, database.py | TC-08, TC-15, TC-18, MT-05, MT-12 | Pass |
| FR-08 | Status management | Must | UC-07 | Class diagram, state machine, status update sequence diagram | main.py, task_manager.py, database.py | TC-09, TC-16, TC-18, MT-06, MT-12 | Pass |
| FR-09 | Task editing | Should | UC-08 | Class diagram, domain model | main.py, task_manager.py, database.py | TC-10, TC-18, TC-20, MT-07 | Pass |
| FR-10 | Task deletion after confirmation | Must | UC-09 | Class diagram, state machine | main.py, task_manager.py, database.py | TC-11, TC-12, TC-19, MT-08 | Pass |

All functional requirements are mapped to their corresponding use cases, design components, implementation modules, and verification activities.

## 3. Non-Functional Requirements Traceability

| ID | Requirement | Priority | Related Use Cases | Design Component | Implementation | Test Cases | Result |
|---|---|---|---|---|---|---|---|
| NFR-01 | Task list display within 2 seconds | Should | UC-02 | Architecture diagram, class diagram | task_manager.py, database.py, main.py | TC-22 | Partial |
| NFR-02 | Capacity of at least 1,000 tasks | Must | UC-01, UC-02 | Conceptual ERD, logical ERD | database.py, task_manager.py, SQLite | TC-22 | Pass |
| NFR-03 | Data persistence | Must | UC-01–UC-09 | Architecture diagram, logical ERD | database.py, SQLite | TC-21 | Pass at persistence component level |
| NFR-04 | Offline operation | Must | UC-01–UC-09 | Architecture diagram | Local Python and SQLite implementation | MT-13 | Reported pass |
| NFR-05 | Priority and status validation | Must | UC-06, UC-07 | Domain model, class diagram, logical ERD | task_manager.py, database.py | TC-15, TC-16, MT-12 | Pass |
| NFR-06 | Understandable error messages | Must | UC-01–UC-09 | Class diagram, architecture diagram, status update sequence diagram | main.py, task_manager.py | MT-09, MT-10, MT-11, MT-12 | Pass |

Non-functional requirements are associated with the use cases affected by their quality attributes and operational constraints.

## 4. Optional and Excluded Requirements

| ID | Requirement | Priority | Use Case | Design | Implementation | Testing | Status |
|---|---|---|---|---|---|---|---|
| EXT-01 | Task searching | Could | N/A | N/A | Not implemented | Not tested | Deferred |
| EXT-02 | Task filtering | Could | N/A | N/A | Not implemented | Not tested | Deferred |
| EXT-03 | User authentication | Won't | N/A | N/A | Not implemented | Not tested | Excluded |
| EXT-04 | Online synchronization and collaboration | Won't | N/A | N/A | Not implemented | Not tested | Excluded |
| EXT-05 | Notifications and reminders | Won't | N/A | N/A | Not implemented | Not tested | Excluded |
| EXT-06 | Graphical user interface | Won't | N/A | N/A | Not implemented | Not tested | Excluded |

These requirements are documented to maintain a clear project scope. Their absence does not represent an implementation defect.

## 5. Backward Test Traceability

### 5.1 Automated Test Mapping

| Test ID | Test Description | Related Requirements |
|---|---|---|
| TC-01 | Create task | FR-01 |
| TC-02 | Default values | FR-01 |
| TC-03 | Unique ID and timestamp | FR-02 |
| TC-04 | List tasks | FR-03 |
| TC-05 | View task | FR-04 |
| TC-06 | Assign task | FR-05 |
| TC-07 | Reassign task | FR-06 |
| TC-08 | Change priority | FR-07 |
| TC-09 | Change status | FR-08 |
| TC-10 | Edit task | FR-09 |
| TC-11 | Delete task | FR-10 |
| TC-12 | Delete confirmation | FR-10 |
| TC-13 | Empty title | FR-01 |
| TC-14 | Whitespace-only title | FR-01 |
| TC-15 | Invalid priority | FR-07, NFR-05 |
| TC-16 | Invalid status | FR-08, NFR-05 |
| TC-17 | Retrieve nonexistent task | FR-04 |
| TC-18 | Update nonexistent task | FR-05–FR-09 |
| TC-19 | Delete nonexistent task | FR-10 |
| TC-20 | Invalid task update | FR-09 |
| TC-21 | Database persistence | NFR-03 |
| TC-22 | Performance and capacity | NFR-01, NFR-02 |

### 5.2 Manual Test Mapping

| Test ID | Test Description | Related Requirements |
|---|---|---|
| MT-01 | Create task | FR-01, FR-02 |
| MT-02 | List all tasks | FR-03 |
| MT-03 | View task details | FR-04 |
| MT-04 | Assign and reassign tasks | FR-05, FR-06 |
| MT-05 | Change task priority | FR-07 |
| MT-06 | Change task status | FR-08 |
| MT-07 | Edit task details | FR-09 |
| MT-08 | Delete task with confirmation | FR-10 |
| MT-09 | Invalid menu option | NFR-06 |
| MT-10 | Empty task title | FR-01, NFR-06 |
| MT-11 | Nonexistent task ID | FR-04, NFR-06 |
| MT-12 | Invalid priority or status | FR-07, FR-08, NFR-05, NFR-06 |
| MT-13 | Offline operation | NFR-04 |

Every documented automated and manual test case is associated with at least one software requirement.

## 6. Traceability and Verification Summary

### 6.1 Requirement Metrics

| Metric | Result |
|---|---:|
| Functional requirements | 10 |
| Non-functional requirements | 6 |
| Optional and excluded requirements | 6 |
| Total documented requirements | 22 |
| In-scope requirements | 16 |
| Must-have requirements | 14 |
| Should-have requirements | 2 |
| Could-have requirements | 2 |
| Won't-have requirements | 4 |
| In-scope requirements mapped to implementation | 16 |
| In-scope requirements mapped to testing | 16 |
| Must-have requirements with complete traceability links | 14 |
| In-scope requirements traceability coverage | 100% |

### 6.2 Testing Metrics

| Metric | Result |
|---|---:|
| Automated tests executed | 22 |
| Automated tests passed | 22 |
| Automated tests failed | 0 |
| Automated test success rate | 100% |
| Automated tests linked to requirements | 22 |
| Automated tests without requirement mappings | 0 |
| Documented manual test cases | 13 |
| Manual tests without requirement mappings | 0 |
| Automated statement coverage | 44% |

### 6.3 Traceability Coverage Calculation

Traceability coverage is calculated using the number of in-scope requirements with established use case, design, implementation, and testing mappings.

Traceability coverage = (16 / 16) × 100 = 100%

Must-have requirement traceability = (14 / 14) × 100 = 100%

Requirements traceability coverage measures the completeness of documented relationships. It does not indicate that every acceptance criterion or source code statement has been tested.

Automated statement coverage is measured separately and is currently 44%.

## 7. Traceability Gaps and Limitations

| Requirement or Area | Identified Gap | Recommended Action |
|---|---|---|
| NFR-01 | Retrieval time was measured, but complete CLI rendering time was not measured. | Measure end-to-end task list display time. |
| NFR-03 | Automated persistence testing uses a new TaskManager instance rather than a complete application restart. | Perform an independent application restart test. |
| NFR-04 | Verification depends on reported manual offline testing. | Retain evidence of execution with network connectivity disabled. |
| FR-08 | Exhaustive testing of every possible status transition was not established. | Add automated tests for every valid transition. |
| Automated code coverage | Overall statement coverage is 44%. | Expand automated TaskManager and CLI testing. |
| EXT-01–EXT-02 | Optional features are not implemented or tested. | Consider implementation in future versions. |
| EXT-03–EXT-06 | Features are intentionally excluded. | No action required within the current scope. |

No in-scope requirement lacks a documented verification mapping.

No documented automated or manual test case lacks a requirement mapping.

However, some requirements have limited or partial verification evidence, as described above.

## 8. Traceability Maintenance

The traceability matrix should be updated whenever:

- A requirement is added, removed, or modified.
- A use case or design model is changed.
- An implementation component is modified.
- A test case is added or updated.
- A defect affects requirement verification.

Maintaining these relationships reduces inconsistencies between project documentation and implementation.

## 9. Supporting Evidence

- [Software Requirements Specification](requirements.md)
- [Design Documentation](../design/)
- [Design Diagrams](../diagrams/)
- [Automated Tests](../../tests/test_task_manager.py)
- [Software Testing Report](../testing/testing_report.md)
- [Code Coverage Report](../testing/coverage_report.txt)
- [Testing Screenshots](../testing/screenshots/)
- [Application Source Code](../../src/)

## 10. Conclusion

All 16 in-scope requirements are mapped to relevant use cases, design components, implementation modules, and verification activities.

All 14 Must-have requirements have complete documented traceability links.

All 22 automated tests passed successfully, and all documented test cases are associated with relevant requirements.

The matrix also identifies deferred functionality, excluded requirements, partial performance verification, and limitations in automated testing coverage.

These relationships establish consistency between the requirements specification, software design, implementation, and testing documentation while providing a foundation for future maintenance and development.