# Quickstart Guide: Phase I - In-Memory Python CLI Todo Application

**Date**: 2026-02-05
**Feature**: Phase I - In-Memory Python CLI Todo Application
**Branch**: 001-todo-app

## Overview

This quickstart guide provides essential information to understand, develop, and run the Phase I In-Memory Python CLI Todo Application. The application implements a simple but complete task management system using only Python standard library components.

## Prerequisites

- Python 3.13 or higher
- Terminal/console access
- No external dependencies required

## Project Structure

```
todo-cli-app/
├── src/
│   ├── models/
│   │   └── task.py          # Task data model and in-memory storage
│   ├── services/
│   │   └── task_service.py  # Business logic for task operations
│   └── cli/
│       └── main.py          # Main CLI application entry point
├── todo_cli.py              # Single-file entry point (main application)
├── specs/
│   └── 001-todo-app/        # Feature specifications and plans
│       ├── spec.md
│       ├── plan.md
│       ├── research.md
│       ├── data-model.md
│       ├── quickstart.md
│       └── contracts/
└── README.md
```

## Running the Application

### Direct Execution
```bash
python todo_cli.py
```

### Expected Behavior
1. Application starts and displays main menu
2. User can select operations from the menu
3. All data exists only in memory (lost on restart)
4. Application handles invalid inputs gracefully

## Core Features

### 1. Add Task
- Creates a new task with required title and optional description
- Assigns unique auto-incrementing ID
- Marks task as incomplete by default

### 2. View Tasks
- Displays all tasks with ID, title, and completion status
- Shows completion status as "✓" for completed, "○" for pending

### 3. Update Task
- Modifies existing task's title and/or description
- Preserves task identity (ID remains unchanged)
- Validates input before updating

### 4. Delete Task
- Removes specified task by ID
- Handles invalid IDs gracefully

### 5. Mark Task Complete/Incomplete
- Toggles completion status of specified task
- Updates status immediately in display

## Development Guidelines

### Code Organization
- **Models**: Data structures and in-memory storage logic
- **Services**: Business logic and validation rules
- **CLI**: User interface and input processing

### Key Implementation Notes
1. Use only Python standard library
2. Implement proper input validation
3. Handle errors gracefully without crashing
4. Maintain clear separation of concerns
5. Follow consistent formatting for output

### Error Handling
- Invalid task IDs should display error message and return to menu
- Empty titles should be rejected with appropriate message
- Malformed input should be handled gracefully

## Configuration

No configuration files needed. All settings are hardcoded for simplicity.

## Testing

Manual testing approach:
1. Execute each menu option
2. Test with valid and invalid inputs
3. Verify all 5 required features work
4. Confirm application handles errors gracefully
5. Verify in-memory behavior (data lost on restart)

## Limitations

- Single-user application
- In-memory storage only (no persistence)
- No advanced features (tags, due dates, priorities)
- Terminal-based interface only
- No authentication or user management

## Troubleshooting

### Common Issues
- **Application crashes**: Check input validation implementation
- **Duplicate IDs**: Verify ID generation logic
- **Invalid input not handled**: Review error handling code
- **Data not persisting**: This is expected behavior (in-memory only)

## Next Steps

This application serves as the foundation for Phase II (web application). Future phases will build upon this CLI implementation with additional features and capabilities while maintaining the core task management functionality.