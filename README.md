# Python To-Do App

A simple, menu-driven To-Do application for Python 3. Tasks are kept in
memory while the program runs and are not saved after it exits.

## Run the application

```bash
python3 main.py
```

Choose a menu number to add, view, update, delete, or complete a task. Choose
`6` to exit.

## Functions

- `add_task(tasks)` asks for a description and adds a new, incomplete task.
- `view_tasks(tasks)` displays each task and whether it is completed.
- `select_task(tasks)` checks a task number and returns its list index.
- `update_task(tasks)` changes the description of a selected task.
- `delete_task(tasks)` removes a selected task.
- `complete_task(tasks)` marks a selected task as completed.
- `main()` creates the task list and runs the menu until the user exits.

Empty task descriptions, invalid menu choices, and invalid task numbers are
handled with messages instead of crashing the application.
