#!/usr/bin/env python3
"""Simple Todo List Application"""

import sys
import os

TASKS_FILE = "tasks.txt"


class Todo:
    def __init__(self):
        self.tasks = []
        self.load_tasks()

    def load_tasks(self):
        if os.path.exists(TASKS_FILE):
            with open(TASKS_FILE, "r") as f:
                self.tasks = [line.strip() for line in f if line.strip()]

    def save_tasks(self):
        if os.path.exists(TASKS_FILE):
            import shutil

            shutil.copy(TASKS_FILE, TASKS_FILE + ".bak")
        with open(TASKS_FILE, "w") as f:
            for task in self.tasks:
                f.write(task + "\n")

    def add(self, task, priority="medium"):
        if priority in ["high", "medium", "low"]:
            task = f"[{priority.upper()}] {task}"
        self.tasks.append(task)
        self.save_tasks()
        print(f"Added: {task}")

    def list_tasks(self):
        if not self.tasks:
            print("No tasks found.")
            return
        for i, task in enumerate(self.tasks, 1):
            print(f"{i}. {task}")

    def delete(self, index):
        if index < 1 or index > len(self.tasks):
            print(f"Task {index} not found.")
            return
        task = self.tasks.pop(index - 1)
        self.save_tasks()
        print(f"Deleted: {task}")

    def done(self, index):
        try:
            task = self.tasks[index - 1]
            self.tasks[index - 1] = f"[DONE] {task}"
            self.save_tasks()
            print(f"Marked as done: {task}")
        except IndexError:
            print(f"Task {index} not found.")

    def undo(self):
        if os.path.exists(TASKS_FILE + ".bak"):
            with open(TASKS_FILE + ".bak", "r") as f:
                self.tasks = [line.strip() for line in f if line.strip()]
            self.save_tasks()
            print("Undo successful")
        else:
            print("Nothing to undo")


def main():
    todo = Todo()
    if len(sys.argv) < 2:
        print("Usage: python todo.py <command> [args]")
        print("Commands: add, list, delete, done, undo")
        return

    command = sys.argv[1]

    if command == "add" and len(sys.argv) > 2:
        priority = "medium"
        if "--high" in sys.argv:
            priority = "high"
        elif "--low" in sys.argv:
            priority = "low"
        args = [a for a in sys.argv[2:] if not a.startswith("--")]
        todo.add(" ".join(args), priority)
    elif command == "list":
        todo.list_tasks()
    elif command == "done" and len(sys.argv) > 2:
        try:
            todo.done(int(sys.argv[2]))
        except ValueError:
            print("Invalid task number")
    elif command == "delete" and len(sys.argv) > 2:
        try:
            todo.delete(int(sys.argv[2]))
        except ValueError:
            print("Invalid task number")
    elif command == "undo":
        todo.undo()
    else:
        print("Unknown command")


if __name__ == "__main__":
    main()
