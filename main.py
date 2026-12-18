def add_task(tasks):
    """Ask for a task description and add it to the in-memory task list."""
    description = input("Enter a task: ").strip()
    if not description:
        print("Task description cannot be empty.")
        return

    tasks.append({"description": description, "completed": False})
    print("Task added.")


def view_tasks(tasks):
    """Print every task with its number and completion status."""
    if not tasks:
        print("No tasks yet.")
        return

    for number, task in enumerate(tasks, start=1):
        status = "completed" if task["completed"] else "not completed"
        print(f"{number}. [{status}] {task['description']}")


def select_task(tasks):
    """Return the chosen task's list index, or None for invalid input."""
    if not tasks:
        print("There are no tasks to select.")
        return None

    try:
        number = int(input("Enter a task number: "))
    except ValueError:
        print("Please enter a valid task number.")
        return None

    if number < 1 or number > len(tasks):
        print("Task number is out of range.")
        return None

    return number - 1


def update_task(tasks):
    """Replace the description of a selected task."""
    index = select_task(tasks)
    if index is None:
        return

    description = input("Enter the new task description: ").strip()
    if not description:
        print("Task description cannot be empty.")
        return

    tasks[index]["description"] = description
    print("Task updated.")


def delete_task(tasks):
    """Remove a selected task from the task list."""
    index = select_task(tasks)
    if index is None:
        return

    removed_task = tasks.pop(index)
    print(f"Deleted task: {removed_task['description']}")


def complete_task(tasks):
    """Mark a selected task as completed."""
    index = select_task(tasks)
    if index is None:
        return

    tasks[index]["completed"] = True
    print("Task marked as completed.")


def main():
    """Run the menu until the user chooses to exit."""
    tasks = []
    actions = {
        "1": add_task,
        "2": view_tasks,
        "3": update_task,
        "4": delete_task,
        "5": complete_task,
    }

    while True:
        print(
            "\nTo-Do List\n"
            "1. Add a task\n"
            "2. View all tasks\n"
            "3. Update a task\n"
            "4. Delete a task\n"
            "5. Mark a task as completed\n"
            "6. Exit"
        )
        choice = input("Choose an option (1-6): ").strip()

        if choice == "6":
            print("Goodbye!")
            break
        if choice in actions:
            actions[choice](tasks)
        else:
            print("Invalid option. Please choose a number from 1 to 6.")


if __name__ == "__main__":
    main()
