# CLI Interface Contract: Phase I - In-Memory Python CLI Todo Application

**Date**: 2026-02-05
**Feature**: Phase I - In-Memory Python CLI Todo Application
**Branch**: 001-todo-app

## Overview

This document defines the interface contract for the CLI application, specifying the expected input/output behavior and interaction patterns for the todo application.

## CLI Commands and Operations

### Main Menu Interface

#### Command: Main Menu Display
- **Input**: Application start / Return to main menu
- **Output**:
  ```
  =====================
  Todo CLI Application
  =====================
  1. Add Task
  2. View Tasks
  3. Update Task
  4. Delete Task
  5. Mark Task Complete
  6. Exit
  Choose an option (1-6):
  ```
- **Behavior**: Displays main menu options for user selection

### Operation 1: Add Task

#### Command: Add Task
- **Input**: User selects option 1, then provides:
  - Title (required, string)
  - Description (optional, string)
- **Output**:
  ```
  Enter task title: [user input]
  Enter task description (optional): [user input or empty]
  Task added successfully with ID: [ID]
  ```
- **Success Result**: New task created with unique ID, title, description, and completion status=False
- **Error Handling**:
  - If title is empty: "Error: Task title cannot be empty. Please try again."
  - Return to main menu after operation

### Operation 2: View Tasks

#### Command: View Tasks
- **Input**: User selects option 2
- **Output**:
  ```
  All Tasks:
  [ID] [Completion Symbol] Title - Description
  OR
  No tasks found.
  ```
  Example:
  ```
  All Tasks:
  1 ○ Complete project proposal - Draft and submit the project proposal document
  2 ✓ Review code changes - Go through the pull request and approve
  ```
  - Completion symbol: ○ for incomplete, ✓ for complete
- **Success Result**: All tasks displayed with ID, status, title, and description
- **Error Handling**: If no tasks exist, display "No tasks found."

### Operation 3: Update Task

#### Command: Update Task
- **Input**: User selects option 3, then provides:
  - Task ID (integer)
  - New title (optional, string)
  - New description (optional, string)
- **Output**:
  ```
  Enter task ID to update: [user input]
  Enter new title (leave empty to keep current): [user input or empty]
  Enter new description (leave empty to keep current): [user input or empty]
  Task updated successfully!
  ```
- **Success Result**: Task with specified ID updated with new values (unchanged if input is empty)
- **Error Handling**:
  - If ID not found: "Error: Task with ID [ID] not found."
  - Return to main menu after operation

### Operation 4: Delete Task

#### Command: Delete Task
- **Input**: User selects option 4, then provides:
  - Task ID (integer)
- **Output**:
  ```
  Enter task ID to delete: [user input]
  Task deleted successfully!
  ```
- **Success Result**: Task with specified ID removed from storage
- **Error Handling**:
  - If ID not found: "Error: Task with ID [ID] not found."
  - Return to main menu after operation

### Operation 5: Mark Task Complete

#### Command: Mark Task Complete
- **Input**: User selects option 5, then provides:
  - Task ID (integer)
  - Completion status (toggle or specific value)
- **Output**:
  ```
  Enter task ID to mark (toggle completion): [user input]
  Task [ID] marked as [complete/incomplete]!
  ```
- **Success Result**: Task with specified ID has completion status toggled
- **Error Handling**:
  - If ID not found: "Error: Task with ID [ID] not found."
  - Return to main menu after operation

### Operation 6: Exit

#### Command: Exit
- **Input**: User selects option 6
- **Output**: Application terminates with message
  ```
  Goodbye!
  ```
- **Success Result**: Application exits cleanly
- **Error Handling**: N/A

## Data Format Specifications

### Task Object Structure
```python
{
    "id": integer,           # Unique identifier (positive integer)
    "title": string,         # Required task title (non-empty)
    "description": string,   # Optional task description
    "completed": boolean     # Completion status (True/False)
}
```

### Input Validation Rules
- **Task ID**: Must be a positive integer existing in the task list
- **Title**: Must be non-empty string after stripping whitespace
- **Description**: Can be empty string or any text
- **Menu Choice**: Must be integer between 1 and 6

### Error Response Format
All errors follow the format:
```
Error: [descriptive error message]
```

## Session Management

### In-Memory Storage Behavior
- All tasks exist only in memory during application runtime
- Data is cleared when application terminates
- No persistent storage or external dependencies

### Application State
- Single-user, single-session model
- All operations affect the same in-memory data store
- Thread-safe operations not required (single-threaded)

## User Experience Requirements

### Response Times
- Menu display: Immediate (<100ms)
- Task operations: Near instantaneous (<500ms)
- Error feedback: Immediate (<100ms)

### Output Formatting
- Consistent indentation and spacing
- Clear visual separation of sections
- Readable and scannable output
- No cluttered or confusing displays

## Error Conditions and Recovery

### Expected Error Scenarios
1. Invalid task ID provided
2. Empty title during task creation
3. Invalid menu selection
4. Malformed input (non-numeric IDs)

### Recovery Behavior
- Display clear error message
- Return to main menu
- Do not terminate application
- Preserve existing data