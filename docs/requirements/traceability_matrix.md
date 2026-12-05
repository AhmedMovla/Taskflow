# TaskFlow — Requirements Traceability Matrix

## 1. Overview

The Requirements Traceability Matrix (RTM) establishes a relationship between the specified software requirements, implementation components, and verification activities.

Its purpose is to ensure that each requirement is addressed during development and testing.

## 2. Functional Requirements Traceability

| ID | Requirement | Implementation | Verification | Result |
|---|---|---|---|---|
| FR-01 | Task creation | CLI.create_task(), TaskManager.add_task() | Task creation test | Pass |
| FR-02 | Unique ID and timestamp | Task, Database, TaskManager.add_task() | ID and timestamp test | Pass |
| FR-03 | List all tasks | CLI.list_tasks(), TaskManager.get_all_tasks() | Task listing test | Pass |
| FR-04 | View task details | CLI.view_task(), TaskManager.get_task_by_id() | Individual task retrieval test | Pass |
| FR-05 | Task assignment | CLI.assign_task(), TaskManager.update_task() | Assignment test | Pass |
| FR-06 | Task reassignment | CLI.assign_task(), TaskManager.update_task() | Reassignment test | Pass |
| FR-07 | Priority management | CLI.change_priority(), TaskManager.update_task() | Priority modification test | Pass |
| FR-08 | Status management | CLI.change_status(), TaskManager.update_task() | Status modification test | Pass |
| FR-09 | Task editing | CLI.edit_task(), TaskManager.update_task() | Task editing test | Pass |
| FR-10 | Task deletion after confirmation | CLI.delete_task(), TaskManager.delete_task() | Deletion and confirmation tests | Pass |

## 3. Non-Functional Requirements Traceability

| ID | Requirement | Implementation | Verification | Result |
|---|---|---|---|---|
| NFR-01 | Response time below 2 seconds | TaskManager.get_all_tasks(), Database.fetch_all() | Retrieval of 1,000 tasks in 0.0054 seconds | Partial verification |
| NFR-02 | Capacity of at least 1,000 tasks | SQLite database | 1,000-task capacity test | Pass |
| NFR-03 | Data persistence | Database, SQLite | Persistence test | Pass |
| NFR-04 | Offline operation | Local Python and SQLite architecture | Manual offline operation test | Pass |
| NFR-05 | Priority and status validation | TaskManager validation and SQLite CHECK constraints | Invalid priority and status tests | Pass |
| NFR-06 | Understandable error messages | CLI error handling and TaskManager validation | Manual invalid input tests | Pass |

## 4. Verification Summary

| Metric | Result |
|---|---|
| Total functional requirements | 10 |
| Total non-functional requirements | 6 |
| Total requirements | 16 |
| Requirements addressed by implementation | 16 |
| Requirements verified | 15 |
| Requirements partially verified | 1 |
| Requirements traceability coverage | 100% |
| Automated tests executed | 22 |
| Automated tests passed | 22 |
| Automated tests failed | 0 |
| Automated test success rate | 100% |

The performance test measured task retrieval time rather than the complete CLI rendering time. Therefore, NFR-01 is partially verified.

## 5. Supporting Evidence

- Software Requirements Specification: `requirements.md`
- Automated tests: `../../test/test_task_manager.py`
- Testing report: `../testing/testing_report.md`
- Testing screenshots: `../testing/screenshots/`
- Application source code: `../../src/`

## 6. Conclusion

All 16 specified requirements are addressed by the implementation and mapped to verification activities.

All 22 automated tests passed successfully. Manual testing additionally confirmed offline operation, user interaction, and invalid input handling.

The results demonstrate that TaskFlow satisfies its core functional requirements and provides evidence supporting its non-functional requirements.