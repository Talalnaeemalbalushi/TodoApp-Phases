"""
Task data model and in-memory storage for the Todo CLI Application
"""

# In-memory storage for tasks
tasks = []

# Track the next available ID
_next_task_id = 1


def get_next_task_id():
    """Get the next available task ID"""
    global _next_task_id
    current_id = _next_task_id
    _next_task_id += 1
    return current_id


def reset_task_counter():
    """Reset the task counter (for testing purposes)"""
    global _next_task_id
    _next_task_id = 1


def validate_title(title):
    """
    Validate that the title is not empty or whitespace-only

    Args:
        title (str): The title to validate

    Returns:
        bool: True if valid, False otherwise
    """
    return title is not None and title.strip() != ""


def get_all_tasks():
    """
    Get all tasks from in-memory storage

    Returns:
        list: List of all tasks
    """
    return tasks


def get_task_by_id(task_id):
    """
    Get a specific task by ID

    Args:
        task_id (int): The ID of the task to retrieve

    Returns:
        dict or None: The task if found, None otherwise
    """
    for task in tasks:
        if task['id'] == task_id:
            return task
    return None


def add_task(title, description=""):
    """
    Add a new task to in-memory storage

    Args:
        title (str): The title of the task
        description (str): Optional description of the task

    Returns:
        dict: The created task
    """
    global _next_task_id

    if not validate_title(title):
        raise ValueError("Task title cannot be empty or whitespace-only")

    task = {
        'id': get_next_task_id(),
        'title': title.strip(),
        'description': description.strip() if description else "",
        'completed': False
    }

    tasks.append(task)
    return task


def update_task(task_id, title=None, description=None):
    """
    Update an existing task

    Args:
        task_id (int): The ID of the task to update
        title (str, optional): New title for the task
        description (str, optional): New description for the task

    Returns:
        dict or None: Updated task if found, None otherwise
    """
    task = get_task_by_id(task_id)
    if task:
        if title is not None:
            if not validate_title(title):
                raise ValueError("Task title cannot be empty or whitespace-only")
            task['title'] = title.strip()

        if description is not None:
            task['description'] = description.strip() if description else ""

        return task
    return None


def delete_task(task_id):
    """
    Delete a task by ID

    Args:
        task_id (int): The ID of the task to delete

    Returns:
        bool: True if task was deleted, False if not found
    """
    global tasks
    initial_length = len(tasks)

    tasks = [task for task in tasks if task['id'] != task_id]

    # If a task was removed, update the ID counter to prevent gaps
    if len(tasks) < initial_length:
        return True
    return False


def toggle_task_completion(task_id):
    """
    Toggle the completion status of a task

    Args:
        task_id (int): The ID of the task to toggle

    Returns:
        dict or None: Updated task if found, None otherwise
    """
    task = get_task_by_id(task_id)
    if task:
        task['completed'] = not task['completed']
        return task
    return None


def clear_all_tasks():
    """
    Clear all tasks from memory (used when restarting the application)
    """
    global tasks, _next_task_id
    tasks.clear()
    _next_task_id = 1