# Data Model: Phase I - In-Memory Python CLI Todo Application

**Date**: 2026-02-05
**Feature**: Phase I - In-Memory Python CLI Todo Application
**Branch**: 001-todo-app

## Overview

This document defines the data model for the Phase I In-Memory Python CLI Todo Application. The model captures the essential entities and their relationships required to implement the task management functionality.

## Core Entities

### Task Entity

**Definition**: The primary entity representing a user's todo item in the system.

**Attributes**:
- `id`: Integer (Required, Unique, Auto-generated)
  - Unique identifier for the task
  - Auto-incrementing sequence starting from 1
  - Primary key for identification and lookup

- `title`: String (Required)
  - The main text content of the task
  - Required field during creation
  - User-defined content

- `description`: String (Optional)
  - Additional details about the task
  - Optional field during creation and modification
  - May be empty or null

- `completed`: Boolean (Required, Default: False)
  - Completion status of the task
  - Tracks whether the task is completed (True) or pending (False)
  - Default value is False upon creation

**Validation Rules**:
1. `id` must be a positive integer
2. `title` must not be empty or whitespace-only
3. `completed` must be either True or False
4. Each `id` must be unique within the system

**State Transitions**:
- Initial state: `completed = False`
- Transition to complete: `completed = True` (via mark complete operation)
- Transition to incomplete: `completed = False` (via update operation)

## Data Relationships

### Task Collection
- All Task entities are stored in a single in-memory collection
- Collection maintains insertion order (optional, may be sorted for display)
- No foreign key relationships (standalone entity)

## In-Memory Storage Structure

### Storage Container
```python
tasks = [
    {
        "id": 1,
        "title": "Sample task",
        "description": "Optional description",
        "completed": False
    },
    {
        "id": 2,
        "title": "Another task",
        "description": "",
        "completed": True
    }
]
```

### ID Management
- Current maximum ID tracker: `next_task_id = len(tasks) + 1`
- Sequential assignment ensuring uniqueness
- Gap handling: No reuse of deleted task IDs

## Operations

### Create Task
- Generate next available ID
- Validate title is not empty
- Set completed to False by default
- Add to tasks collection

### Read Task(s)
- Retrieve individual task by ID
- Retrieve all tasks for display
- Apply filters as needed (completed/incomplete)

### Update Task
- Locate task by ID
- Modify title and/or description
- Preserve task identity (ID remains unchanged)

### Delete Task
- Locate task by ID
- Remove from collection
- Maintain data integrity

### Toggle Completion
- Locate task by ID
- Flip completed status (True ↔ False)
- Update in collection

## Constraints

### Functional Constraints
1. All data exists only in memory
2. Data is lost when application terminates
3. No concurrent access (single-user application)
4. All operations are synchronous

### Validation Constraints
1. Duplicate IDs are prohibited
2. Empty titles are not allowed
3. Invalid IDs in operations are handled gracefully
4. Type safety enforced through validation

## Sample Data Representation

### Pending Task
```python
{
    "id": 1,
    "title": "Complete project proposal",
    "description": "Draft and submit the project proposal document",
    "completed": False
}
```

### Completed Task
```python
{
    "id": 2,
    "title": "Review code changes",
    "description": "Go through the pull request and approve",
    "completed": True
}
```

## Data Lifecycle

1. **Creation**: New task added with ID assignment and default completion status
2. **Modification**: Task properties updated while preserving ID
3. **Completion**: Task status toggled to reflect completion
4. **Deletion**: Task removed from collection
5. **Reset**: All data cleared on application restart