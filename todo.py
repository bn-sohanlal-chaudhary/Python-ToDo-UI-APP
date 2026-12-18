import sqlite3
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk


class TaskStore:
    def __init__(self, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        self.connection = sqlite3.connect(path)
        with self.connection:
            self.connection.execute(
                "CREATE TABLE IF NOT EXISTS tasks "
                "(id INTEGER PRIMARY KEY, title TEXT NOT NULL, "
                "completed INTEGER NOT NULL DEFAULT 0)"
            )

    def list_tasks(self):
        return self.connection.execute(
            "SELECT id, title, completed FROM tasks ORDER BY id"
        ).fetchall()

    def add_task(self, title):
        title = self._validate_title(title)
        with self.connection:
            self.connection.execute("INSERT INTO tasks (title) VALUES (?)", (title,))

    def edit_task(self, task_id, title):
        title = self._validate_title(title)
        with self.connection:
            self.connection.execute(
                "UPDATE tasks SET title = ? WHERE id = ?", (title, task_id)
            )

    def toggle_task(self, task_id):
        with self.connection:
            self.connection.execute(
                "UPDATE tasks SET completed = 1 - completed WHERE id = ?", (task_id,)
            )

    def delete_task(self, task_id):
        with self.connection:
            self.connection.execute("DELETE FROM tasks WHERE id = ?", (task_id,))

    def close(self):
        self.connection.close()

    @staticmethod
    def _validate_title(title):
        title = title.strip()
        if not title:
            raise ValueError("Please enter a task.")
        return title


class TodoApp:
    def __init__(self, root, store):
        self.root = root
        self.store = store
        self.tasks = []
        root.title("To-Do List")
        root.minsize(400, 300)

        frame = ttk.Frame(root, padding=12)
        frame.pack(fill=tk.BOTH, expand=True)
        frame.columnconfigure(0, weight=1)
        frame.rowconfigure(1, weight=1)

        self.entry = ttk.Entry(frame)
        self.entry.grid(row=0, column=0, columnspan=4, sticky="ew", pady=(0, 8))
        self.entry.bind("<Return>", lambda event: self.add_task())
        self.listbox = tk.Listbox(frame, exportselection=False)
        self.listbox.grid(row=1, column=0, columnspan=4, sticky="nsew", pady=(0, 8))
        self.listbox.bind("<<ListboxSelect>>", self.select_task)

        for column, (label, command) in enumerate((
            ("Add", self.add_task),
            ("Save edit", self.edit_task),
            ("Complete / undo", self.toggle_task),
            ("Delete", self.delete_task),
        )):
            ttk.Button(frame, text=label, command=command).grid(
                row=2, column=column, sticky="ew", padx=(0, 4)
            )

        root.protocol("WM_DELETE_WINDOW", self.close)
        self.refresh()
        self.entry.focus_set()

    def refresh(self):
        self.tasks = self.store.list_tasks()
        self.listbox.delete(0, tk.END)
        for _, title, completed in self.tasks:
            self.listbox.insert(tk.END, f"[{'x' if completed else ' '}] {title}")

    def select_task(self, event=None):
        selection = self.listbox.curselection()
        if selection:
            self.entry.delete(0, tk.END)
            self.entry.insert(0, self.tasks[selection[0]][1])

    def selected_id(self):
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showinfo("To-Do List", "Please select a task first.", parent=self.root)
            return None
        return self.tasks[selection[0]][0]

    def perform(self, action):
        try:
            action()
            self.refresh()
            self.entry.delete(0, tk.END)
        except (ValueError, sqlite3.Error) as error:
            messagebox.showerror("To-Do List", str(error), parent=self.root)

    def add_task(self):
        self.perform(lambda: self.store.add_task(self.entry.get()))

    def edit_task(self):
        task_id = self.selected_id()
        if task_id is not None:
            self.perform(lambda: self.store.edit_task(task_id, self.entry.get()))

    def toggle_task(self):
        task_id = self.selected_id()
        if task_id is not None:
            self.perform(lambda: self.store.toggle_task(task_id))

    def delete_task(self):
        task_id = self.selected_id()
        if task_id is not None:
            self.perform(lambda: self.store.delete_task(task_id))

    def close(self):
        self.store.close()
        self.root.destroy()


def main():
    root = tk.Tk()
    try:
        store = TaskStore(Path.home() / ".todo-app" / "tasks.db")
        TodoApp(root, store)
    except (OSError, sqlite3.Error) as error:
        messagebox.showerror("To-Do List", str(error), parent=root)
        root.destroy()
        return
    root.mainloop()


if __name__ == "__main__":
    main()
