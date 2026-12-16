from validation import validate_task, validate_task_id


def add_task(tasks, title, description, due_date, priority):
    validate_task(title, description, due_date, priority)

    task = {
        "id": len(tasks) + 1,
        "title": title,
        "description": description,
        "due_date": due_date,
        "priority": int(priority),
        "completed": False
    }

    tasks.append(task)

    return task