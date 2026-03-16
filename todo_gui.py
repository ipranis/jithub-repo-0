#!/usr/bin/env python3
"""Simple Todo List Application with GUI"""

import sys
import os

try:
    import tkinter as tk
    from tkinter import messagebox
except ImportError:
    print("tkinter not available. Use CLI version instead.")
    sys.exit(1)

TASKS_FILE = "tasks.txt"


class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Todo List")
        self.tasks = []
        self.load_tasks()

        self.setup_ui()

    def setup_ui(self):
        self.frame = tk.Frame(self.root, padx=10, pady=10)
        self.frame.pack(fill=tk.BOTH, expand=True)

        self.entry = tk.Entry(self.frame, width=40)
        self.entry.pack(pady=5)

        self.add_btn = tk.Button(self.frame, text="Add Task", command=self.add_task)
        self.add_btn.pack(pady=5)

        self.listbox = tk.Listbox(self.frame, width=50, height=15)
        self.listbox.pack(pady=5)

        self.delete_btn = tk.Button(
            self.frame, text="Delete Selected", command=self.delete_task
        )
        self.delete_btn.pack(pady=5)

        self.refresh_list()

    def load_tasks(self):
        if os.path.exists(TASKS_FILE):
            with open(TASKS_FILE, "r") as f:
                self.tasks = [line.strip() for line in f if line.strip()]

    def save_tasks(self):
        with open(TASKS_FILE, "w") as f:
            for task in self.tasks:
                f.write(task + "\n")

    def add_task(self):
        task = self.entry.get().strip()
        if task:
            self.tasks.append(task)
            self.save_tasks()
            self.entry.delete(0, tk.END)
            self.refresh_list()

    def delete_task(self):
        selection = self.listbox.curselection()
        if selection:
            index = selection[0]
            self.tasks.pop(index)
            self.save_tasks()
            self.refresh_list()

    def refresh_list(self):
        self.listbox.delete(0, tk.END)
        for task in self.tasks:
            self.listbox.insert(tk.END, task)


def main():
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
