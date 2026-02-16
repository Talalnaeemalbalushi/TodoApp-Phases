# Implementation Tasks: Phase I - In-Memory Python CLI Todo Application

**Feature**: Phase I - In-Memory Python CLI Todo Application
**Branch**: 001-todo-app
**Created**: 2026-02-05
**Based on**: spec.md, plan.md, data-model.md, research.md, quickstart.md

## Overview

This document contains all implementation tasks for the Phase I Todo CLI application. Tasks are organized by user story priority and follow the separation of concerns outlined in the architecture (models, services, CLI).

## Dependencies

- User Story 1 (Add/View Tasks) must be completed before User Story 2 (Update/Complete Tasks)
- User Story 2 must be completed before User Story 3 (Delete Tasks)
- Foundational tasks must be completed before any user story tasks

## Parallel Execution Examples

- Within each user story, model, service, and CLI tasks can often be developed in parallel
- Multiple error handling tasks can be implemented simultaneously across different operations

## Implementation Strategy

- MVP approach: Complete User Story 1 first (Add/View) for basic functionality
- Incremental delivery: Each user story adds complete functionality
- All tasks use only Python standard library as required

---

## Phase 1: Setup Tasks

- [X] T001 Create project structure with src/models/, src/services/, src/cli/ directories
- [X] T002 Initialize todo_cli.py as main application entry point
- [X] T003 Set up requirements.txt with Python 3.13+ specification

---

## Phase 2: Foundational Tasks

- [X] T010 [P] Create Task data model in src/models/task.py with id, title, description, completed attributes
- [X] T011 [P] Implement in-memory task storage in src/models/task.py with list/dictionary structure
- [X] T012 [P] Create ID management functions in src/models/task.py for auto-incrementing IDs
- [X] T013 [P] Implement basic validation functions in src/models/task.py for title validation
- [X] T020 [P] Create TaskService class in src/services/task_service.py
- [X] T021 [P] Implement create_task function in src/services/task_service.py with validation
- [X] T022 [P] Implement get_all_tasks function in src/services/task_service.py
- [X] T023 [P] Implement get_task_by_id function in src/services/task_service.py
- [X] T024 [P] Create main menu structure in src/cli/main.py
- [X] T025 [P] Implement input validation helper functions in src/cli/main.py

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1)

**Goal**: Enable users to create new tasks and see all their tasks in the application

**Independent Test**: Can be fully tested by adding a task and viewing the task list, delivering the fundamental value of task management

**Tasks**:

- [X] T030 [P] [US1] Implement add_task functionality in src/services/task_service.py with unique ID assignment
- [X] T031 [P] [US1] Implement view_tasks functionality in src/services/task_service.py to return all tasks
- [X] T032 [P] [US1] Create add_task CLI handler in src/cli/main.py with input prompts
- [X] T033 [P] [US1] Create view_tasks CLI handler in src/cli/main.py with formatted display
- [X] T034 [P] [US1] Add menu option 1 for Add Task in src/cli/main.py
- [X] T035 [P] [US1] Add menu option 2 for View Tasks in src/cli/main.py
- [X] T036 [US1] Integrate add_task functionality between CLI and service layers
- [X] T037 [US1] Integrate view_tasks functionality between CLI and service layers
- [X] T038 [US1] Test basic add/view workflow in todo_cli.py

---

## Phase 4: User Story 2 - Update and Complete Tasks (Priority: P2)

**Goal**: Enable users to modify existing tasks and mark them as complete

**Independent Test**: Can be fully tested by updating a task and marking it as complete, delivering the value of task lifecycle management

**Tasks**:

- [X] T040 [P] [US2] Implement update_task functionality in src/services/task_service.py with ID lookup
- [X] T041 [P] [US2] Implement toggle_completion functionality in src/services/task_service.py
- [X] T042 [P] [US2] Create update_task CLI handler in src/cli/main.py with input prompts
- [X] T043 [P] [US2] Create mark_complete CLI handler in src/cli/main.py with input prompts
- [X] T044 [P] [US2] Add menu option 3 for Update Task in src/cli/main.py
- [X] T045 [P] [US2] Add menu option 5 for Mark Task Complete in src/cli/main.py
- [X] T046 [US2] Integrate update_task functionality between CLI and service layers
- [X] T047 [US2] Integrate toggle_completion functionality between CLI and service layers
- [X] T048 [US2] Test update/complete workflow in todo_cli.py

---

## Phase 5: User Story 3 - Delete Tasks (Priority: P3)

**Goal**: Enable users to remove tasks they no longer need

**Independent Test**: Can be fully tested by deleting a task and verifying it no longer appears in the task list, delivering the value of task cleanup

**Tasks**:

- [X] T050 [P] [US3] Implement delete_task functionality in src/services/task_service.py with ID validation
- [X] T051 [P] [US3] Create delete_task CLI handler in src/cli/main.py with confirmation prompt
- [X] T052 [P] [US3] Add menu option 4 for Delete Task in src/cli/main.py
- [X] T053 [US3] Integrate delete_task functionality between CLI and service layers
- [X] T054 [US3] Test delete workflow in todo_cli.py

---

## Phase 6: Error Handling and Edge Cases

- [X] T060 Implement error handling for invalid task IDs in all service functions
- [X] T061 Implement error handling for empty titles in create_task function
- [X] T062 Implement graceful error messages in CLI handlers for invalid inputs
- [X] T063 Add validation for menu choice input in main menu loop
- [X] T064 Implement error handling when no tasks exist for display
- [X] T065 Test error scenarios with invalid inputs
- [X] T066 Verify application doesn't crash with malformed input

---

## Phase 7: Polish & Cross-Cutting Concerns

- [X] T070 Add consistent formatting for task display with ID, status symbols (○/✓), title, description
- [X] T071 Implement clean exit functionality with menu option 6
- [X] T072 Add welcome message and clear menu formatting in main CLI
- [X] T073 Optimize in-memory storage for performance with multiple tasks
- [X] T074 Add comprehensive docstrings to all functions and classes
- [X] T075 Perform final integration test of all 5 required features
- [X] T076 Verify all data is stored in memory only and resets on restart
- [X] T077 Clean up unused imports and code paths
- [X] T078 Final validation against all functional requirements (FR-001 through FR-010)