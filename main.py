# Task Management System - Moringa Lab

from task_manager.task_utils import (
    add_task,
    mark_task_complete,
    display_pending_tasks,
    check_progress
)


def main():
    tasks = []

    while True:
        try:
            choice = input(
                "\n1. Add Task\n"
                "2. Mark Task Complete\n"
                "3. View Pending Tasks\n"
                "4. Check Progress\n"
                "5. Exit\n"
                "Enter your choice: "
            )

            if choice == "1":
                title = input("Enter task title: ")
                description = input("Enter task description: ")
                due_date = input("Enter due date (YYYY-MM-DD): ")
                priority = input("Enter priority (1-5): ")

                add_task(
                    tasks,
                    title,
                    description,
                    due_date,
                    priority
                )

                print("Task added successfully!")

            elif choice == "2":
                task_id = input("Enter task ID: ")
                mark_task_complete(tasks, task_id)

            elif choice == "3":
                display_pending_tasks(tasks)

            elif choice == "4":
                check_progress(tasks)

            elif choice == "5":
                print("Exiting Task Management System.")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError as error:
            print(f"Error: {error}")

        except EOFError:
            break


if __name__ == "__main__":
    main()
