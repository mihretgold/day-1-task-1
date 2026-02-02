"""
Simple task list: add, list, and delete tasks.
Tasks are stored in tasks.json in the same directory.
"""

import argparse
import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "tasks.json"


def load_tasks() -> list[str]:
    """Load task list from JSON file. Returns empty list if file missing or invalid."""
    if not DATA_FILE.exists():
        return []
    try:
        with open(DATA_FILE, encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks: list[str]) -> None:
    """Write task list to JSON file."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)


def add_task(text: str) -> None:
    """Append a task and save."""
    tasks = load_tasks()
    tasks.append(text.strip())
    save_tasks(tasks)
    print(f"Added: {text.strip()}")


def list_tasks() -> None:
    """Print numbered task list (1-based)."""
    tasks = load_tasks()
    if not tasks:
        print("No tasks.")
        return
    for i, task in enumerate(tasks, start=1):
        print(f"  {i}. {task}")


def delete_task(index: int) -> None:
    """Remove task at 1-based index and save."""
    tasks = load_tasks()
    if index < 1 or index > len(tasks):
        print(f"Invalid index. Use 1 to {len(tasks)} (or run 'list' to see tasks).")
        return
    removed = tasks.pop(index - 1)
    save_tasks(tasks)
    print(f"Deleted: {removed}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Simple task list: add, list, delete.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("list", help="List all tasks")

    add_p = subparsers.add_parser("add", help="Add a task")
    add_p.add_argument("task", help="Task description")

    del_p = subparsers.add_parser("delete", help="Delete task by number (1-based)")
    del_p.add_argument("index", type=int, help="Task number from 'list'")

    args = parser.parse_args()

    if args.command == "list":
        list_tasks()
    elif args.command == "add":
        add_task(args.task)
    elif args.command == "delete":
        delete_task(args.index)


if __name__ == "__main__":
    main()
