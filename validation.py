def validate_task(title, description, due_date, priority):

    if len(title) < 3:
        raise ValueError("Task title must be at least 3 characters long")

    if not title.strip():
        raise ValueError("Task title cannot be empty")

    if not description.strip():
        raise ValueError("Task description cannot be empty")

    if not due_date.strip():
        raise ValueError("Due date cannot be empty")

    if not priority:
        raise ValueError("Priority cannot be empty")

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