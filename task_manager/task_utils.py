from task_manager.validation import validate_task, validate_task_id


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


def mark_task_complete(tasks, task_id):
    validate_task_id(task_id, tasks)

    task_id = int(task_id)

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            print("Task marked as complete!")
            return task

    raise ValueError("Task does not exist")


def display_pending_tasks(tasks):
    pending_tasks = [
        task for task in tasks
        if not task["completed"]
    ]

    if not pending_tasks:
        print("No pending tasks.")
        return

    for task in pending_tasks:
        print(f"ID: {task['id']}")
        print(f"Title: {task['title']}")
        print(f"Description: {task['description']}")
        print(f"Due Date: {task['due_date']}")
        print(f"Priority: {task['priority']}")
        print("------------------------")


def check_progress(tasks):
    total_tasks = len(tasks)

    if total_tasks == 0:
        print("No tasks available.")
        return

    completed_tasks = sum(
        1 for task in tasks if task["completed"]
    )

    percentage = (completed_tasks / total_tasks) * 100

    print(f"Total tasks: {total_tasks}")
    print(f"Completed tasks: {completed_tasks}")
    print(f"Pending tasks: {total_tasks - completed_tasks}")
    print(f"Progress: {percentage:.2f}%")
