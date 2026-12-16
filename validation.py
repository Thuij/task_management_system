def validate_task(title, description, due_date, priority):

    # Validate task title length
    if not isinstance(title, str) or len(title.strip()) < 3:
        raise ValueError("Task title must be at least 3 characters long")

    # Validate description length
    if not isinstance(description, str) or len(description.strip()) == 0:
        raise ValueError("Task description cannot be empty")

    # Validate due date length
    if not isinstance(due_date, str) or len(due_date.strip()) == 0:
        raise ValueError("Due date cannot be empty")

    # Validate priority
    if not str(priority).strip():
        raise ValueError("Priority cannot be empty")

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

    if len(tasks) == 0:
        raise ValueError("No tasks available")

    if task_id < 1 or task_id > len(tasks):
        raise ValueError("Task does not exist")

    return True
