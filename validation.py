def validate_task(title, description, due_date, priority):
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Task title cannot be empty")

    if len(title) > 50:
        raise ValueError("Task title must not exceed 50 characters")

    if not isinstance(description, str) or not description.strip():
        raise ValueError("Task description cannot be empty")

    if len(description) > 200:
        raise ValueError("Task description must not exceed 200 characters")

    if not isinstance(due_date, str) or not due_date.strip():
        raise ValueError("Due date cannot be empty")

    try:
        from datetime import datetime
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Due date must be in YYYY-MM-DD format")

    try:
        priority = int(priority)
    except (ValueError, TypeError):
        raise ValueError("Priority must be a number")

    if priority < 1 or priority > 5:
        raise ValueError("Priority must be between 1 and 5")

    return True


def validate_task_id(task_id, tasks):
    try:
        task_id = int(task_id)
    except (ValueError, TypeError):
        raise ValueError("Invalid task ID")

    if task_id < 1 or task_id > len(tasks):
        raise ValueError("Task does not exist")

    return True