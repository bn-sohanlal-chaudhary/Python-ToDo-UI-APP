# Python To-Do App

A simple desktop to-do list built with Python, Tkinter, and SQLite.

## Run

Requires Python 3 and Tkinter (on Debian/Ubuntu, install `python3-tk`).

```sh
python3 todo.py
```

Enter a task and select **Add** (or press Enter). Select a task to edit
its text, mark it complete or incomplete, or delete it. Tasks are saved in
`~/.todo-app/tasks.db` and remain available when the app is reopened.

## Test

```sh
python3 -m unittest
```