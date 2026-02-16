"""
Main CLI interface for the Todo CLI Application
"""

import sys
from src.services.task_service import (
    create_task,
    get_all_tasks,
    get_task_by_id,
    update_task,
    delete_task,
    toggle_completion
)


def display_menu():
    """Display the main menu options"""
    print("\n" + "="*21)
    print("Todo CLI Application")
    print("="*21)
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete")
    print("6. Exit")
    print("Choose an option (1-6): ", end="")


def get_user_input(prompt):
    """
    Get user input with basic error handling

    Args:
        prompt (str): The prompt to display

    Returns:
        str: User input or None if interrupted
    """
    try:
        return input(prompt).strip()
    except (KeyboardInterrupt, EOFError):
        print("\n\nGoodbye!")
        sys.exit(0)


def add_task_handler():
    """Handle adding a new task"""
    print("\n--- Add Task ---")
    title = get_user_input("Enter task title: ")

    if not title:
        print("Error: Task title cannot be empty.")
        return

    description = get_user_input("Enter task description (optional, press Enter to skip): ")

    try:
        task = create_task(title, description)
        print(f"Task added successfully with ID: {task['id']}")
    except ValueError as e:
        print(f"Error: {e}")


def view_tasks_handler():
    """Handle viewing all tasks"""
    print("\n--- View Tasks ---")
    tasks = get_all_tasks()

    if not tasks:
        print("No tasks found.")
        return

    print("All Tasks:")
    for task in tasks:
        status_symbol = "✓" if task['completed'] else "○"
        description = f" - {task['description']}" if task['description'] else ""
        print(f"{task['id']:2d} {status_symbol} {task['title']}{description}")


def update_task_handler():
    """Handle updating a task"""
    print("\n--- Update Task ---")

    try:
        task_id_input = get_user_input("Enter task ID to update: ")
        if not task_id_input:
            print("Error: Task ID cannot be empty.")
            return

        task_id = int(task_id_input)
    except ValueError:
        print("Error: Invalid task ID. Please enter a number.")
        return

    # Check if task exists
    existing_task = get_task_by_id(task_id)
    if not existing_task:
        print(f"Error: Task with ID {task_id} not found.")
        return

    print(f"Current task: {existing_task['title']}")
    new_title = get_user_input("Enter new title (leave empty to keep current): ")
    new_description = get_user_input("Enter new description (leave empty to keep current): ")

    # Prepare update parameters
    update_params = {}
    if new_title:
        update_params['title'] = new_title
    if new_description:
        update_params['description'] = new_description

    if not update_params:
        print("No changes provided, task not updated.")
        return

    try:
        updated_task = update_task(task_id, **update_params)
        print(f"Task {task_id} updated successfully!")
    except ValueError as e:
        print(f"Error: {e}")


def delete_task_handler():
    """Handle deleting a task"""
    print("\n--- Delete Task ---")

    try:
        task_id_input = get_user_input("Enter task ID to delete: ")
        if not task_id_input:
            print("Error: Task ID cannot be empty.")
            return

        task_id = int(task_id_input)
    except ValueError:
        print("Error: Invalid task ID. Please enter a number.")
        return

    # Check if task exists
    existing_task = get_task_by_id(task_id)
    if not existing_task:
        print(f"Error: Task with ID {task_id} not found.")
        return

    confirmation = get_user_input(f"Are you sure you want to delete task '{existing_task['title']}'? (y/N): ").lower()

    if confirmation in ['y', 'yes']:
        success = delete_task(task_id)
        if success:
            print(f"Task {task_id} deleted successfully!")
        else:
            print(f"Error: Failed to delete task with ID {task_id}.")
    else:
        print("Task deletion cancelled.")


def mark_task_complete_handler():
    """Handle marking a task as complete/incomplete"""
    print("\n--- Mark Task Complete ---")

    try:
        task_id_input = get_user_input("Enter task ID to mark (toggle completion): ")
        if not task_id_input:
            print("Error: Task ID cannot be empty.")
            return

        task_id = int(task_id_input)
    except ValueError:
        print("Error: Invalid task ID. Please enter a number.")
        return

    # Check if task exists
    existing_task = get_task_by_id(task_id)
    if not existing_task:
        print(f"Error: Task with ID {task_id} not found.")
        return

    try:
        updated_task = toggle_completion(task_id)
        status = "complete" if updated_task['completed'] else "incomplete"
        print(f"Task {task_id} marked as {status}!")
    except Exception as e:
        print(f"Error: {e}")


def exit_handler():
    """Handle exiting the application"""
    print("Goodbye!")
    sys.exit(0)


def handle_menu_choice(choice):
    """
    Handle the user's menu choice

    Args:
        choice (str): The user's menu choice

    Returns:
        bool: True if the application should continue, False if it should exit
    """
    try:
        choice_num = int(choice)
    except ValueError:
        print("Error: Please enter a valid number (1-6).")
        return True  # Continue running

    if choice_num == 1:
        add_task_handler()
    elif choice_num == 2:
        view_tasks_handler()
    elif choice_num == 3:
        update_task_handler()
    elif choice_num == 4:
        delete_task_handler()
    elif choice_num == 5:
        mark_task_complete_handler()
    elif choice_num == 6:
        exit_handler()
    else:
        print("Error: Please enter a number between 1 and 6.")

    return True  # Continue running unless exit_handler() is called


def main():
    """Main application loop"""
    print("Welcome to the Todo CLI Application!")

    while True:
        try:
            display_menu()
            choice = input().strip()

            if not handle_menu_choice(choice):
                break

        except (KeyboardInterrupt, EOFError):
            print("\n\nGoodbye!")
            break


if __name__ == "__main__":
    main()