---

description: "Task list for Console Todo Application implementation"
---

# Tasks: Console Todo Application

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The feature specification requests test coverage, so test tasks are included.
**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan with src/ and tests/ directories
- [X] T002 Initialize Python project with basic configuration files
- [X] T003 [P] Configure pytest for testing in the project

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 [P] Create Task model in src/models/task.py with validation
- [X] T005 [P] Create TaskRepository in src/lib/storage.py for in-memory storage
- [X] T006 Create TaskService in src/services/task_service.py with business logic
- [ ] T007 Configure error handling and validation utilities
- [X] T008 Setup basic CLI structure in src/cli/todo_app.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add tasks to their todo list and view them with their status

**Independent Test**: Can be fully tested by adding multiple tasks and viewing them to verify they appear correctly with status and timestamp.

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T009 [P] [US1] Unit test for Task model validation in tests/unit/models/test_task.py
- [X] T010 [P] [US1] Unit test for TaskRepository add functionality in tests/unit/lib/test_storage.py
- [X] T011 [P] [US1] Unit test for TaskRepository list functionality in tests/unit/lib/test_storage.py
- [X] T012 [P] [US1] Unit test for TaskService add_task in tests/unit/services/test_task_service.py
- [X] T013 [P] [US1] Unit test for TaskService list_tasks in tests/unit/services/test_task_service.py

### Implementation for User Story 1

- [X] T014 [P] [US1] Implement Task model validation methods in src/models/task.py
- [X] T015 [P] [US1] Implement TaskRepository add_task method in src/lib/storage.py
- [X] T016 [P] [US1] Implement TaskRepository list_tasks method in src/lib/storage.py
- [X] T017 [US1] Implement TaskService add_task method in src/services/task_service.py
- [X] T018 [US1] Implement TaskService list_tasks method in src/services/task_service.py
- [X] T019 [US1] Implement CLI interface for adding tasks in src/cli/todo_app.py
- [X] T020 [US1] Implement CLI interface for viewing tasks in src/cli/todo_app.py
- [X] T021 [US1] Add validation and error handling for add/view operations

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Update and Complete Tasks (Priority: P2)

**Goal**: Enable users to update existing tasks and mark them as complete

**Independent Test**: Can be fully tested by creating tasks, updating them, and marking them complete to verify changes are reflected.

### Tests for User Story 2 ⚠️

- [X] T022 [P] [US2] Unit test for Task update methods in tests/unit/models/test_task.py
- [X] T023 [P] [US2] Unit test for TaskService update_task in tests/unit/services/test_task_service.py
- [X] T024 [P] [US2] Unit test for TaskService mark_task_complete in tests/unit/services/test_task_service.py
- [X] T025 [P] [US2] Unit test for TaskRepository update_task in tests/unit/lib/test_storage.py
- [X] T026 [P] [US2] Unit test for TaskRepository mark_task_complete in tests/unit/lib/test_storage.py

### Implementation for User Story 2

- [X] T027 [P] [US2] Implement Task update methods in src/models/task.py
- [X] T028 [P] [US2] Implement TaskRepository update_task method in src/lib/storage.py
- [X] T029 [P] [US2] Implement TaskRepository mark_task_complete method in src/lib/storage.py
- [X] T030 [US2] Implement TaskService update_task method in src/services/task_service.py
- [X] T031 [US2] Implement TaskService mark_task_complete method in src/services/task_service.py
- [X] T032 [US2] Implement CLI interface for updating tasks in src/cli/todo_app.py
- [X] T033 [US2] Implement CLI interface for marking tasks complete in src/cli/todo_app.py
- [X] T034 [US2] Add validation and error handling for update/complete operations

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Delete Tasks (Priority: P3)

**Goal**: Enable users to delete tasks that they no longer need

**Independent Test**: Can be fully tested by creating tasks, deleting them, and verifying they no longer appear in the list.

### Tests for User Story 3 ⚠️

- [X] T035 [P] [US3] Unit test for TaskRepository delete_task in tests/unit/lib/test_storage.py
- [X] T036 [P] [US3] Unit test for TaskService delete_task in tests/unit/services/test_task_service.py
- [X] T037 [P] [US3] Integration test for end-to-end delete functionality in tests/integration/test_end_to_end.py

### Implementation for User Story 3

- [X] T038 [P] [US3] Implement TaskRepository delete_task method in src/lib/storage.py
- [X] T039 [US3] Implement TaskService delete_task method in src/services/task_service.py
- [X] T040 [US3] Implement CLI interface for deleting tasks in src/cli/todo_app.py
- [X] T041 [US3] Add validation and error handling for delete operations
- [X] T042 [US3] Handle edge case: deleting non-existent tasks

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T043 [P] Documentation updates in README.md
- [ ] T044 Code cleanup and refactoring across all modules
- [ ] T045 [P] Additional unit tests in tests/unit/
- [X] T046 [P] Integration tests for complete user workflows in tests/integration/
- [ ] T047 Run quickstart.md validation
- [ ] T048 Final end-to-end testing of all functionality

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: "Unit test for Task model validation in tests/unit/models/test_task.py"
Task: "Unit test for TaskRepository add functionality in tests/unit/lib/test_storage.py"
Task: "Unit test for TaskRepository list functionality in tests/unit/lib/test_storage.py"
Task: "Unit test for TaskService add_task in tests/unit/services/test_task_service.py"
Task: "Unit test for TaskService list_tasks in tests/unit/services/test_task_service.py"

# Launch all models for User Story 1 together:
Task: "Implement Task model validation methods in src/models/task.py"
Task: "Implement TaskRepository add_task method in src/lib/storage.py"
Task: "Implement TaskRepository list_tasks method in src/lib/storage.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence