"""
Task service layer for the Todo CLI Application
Handles business logic for task operations
"""

from src.models.task import (
    add_task as model_add_task,
    get_all_tasks as model_get_all_tasks,
    get_task_by_id as model_get_task_by_id,
    update_task as model_update_task,
    delete_task as model_delete_task,
    toggle_task_completion as model_toggle_task_completion,
    validate_title as model_validate_title
)


def create_task(title, description=""):
    """
    Create a new task with validation

    Args:
        title (str): The title of the task
        description (str): Optional description of the task

    Returns:
        dict: The created task

    Raises:
        ValueError: If title is invalid
    """
    if not model_validate_title(title):
        raise ValueError("Task title cannot be empty or whitespace-only")

    return model_add_task(title, description)


def get_all_tasks():
    """
    Get all tasks

    Returns:
        list: List of all tasks
    """
    return model_get_all_tasks()


def get_task_by_id(task_id):
    """
    Get a task by ID

    Args:
        task_id (int): The ID of the task to retrieve

    Returns:
        dict or None: The task if found, None otherwise
    """
    return model_get_task_by_id(task_id)


def update_task(task_id, title=None, description=None):
    """
    Update a task with validation

    Args:
        task_id (int): The ID of the task to update
        title (str, optional): New title for the task
        description (str, optional): New description for the task

    Returns:
        dict or None: Updated task if found, None otherwise

    Raises:
        ValueError: If title is invalid
    """
    # If title is being updated, validate it
    if title is not None and not model_validate_title(title):
        raise ValueError("Task title cannot be empty or whitespace-only")

    return model_update_task(task_id, title, description)


def delete_task(task_id):
    """
    Delete a task by ID

    Args:
        task_id (int): The ID of the task to delete

    Returns:
        bool: True if task was deleted, False if not found
    """
    return model_delete_task(task_id)


def toggle_completion(task_id):
    """
    Toggle the completion status of a task

    Args:
        task_id (int): The ID of the task to toggle

    Returns:
        dict or None: Updated task if found, None otherwise
    """
    return model_toggle_task_completion(task_id)


def validate_task_input(title=None):
    """
    Validate task input

    Args:
        title (str, optional): Title to validate

    Returns:
        bool: True if valid, False otherwise
    """
    if title is not None:
        return model_validate_title(title)
    return True