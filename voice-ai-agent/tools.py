"""To-Do management tools with JSON file storage."""

from __future__ import annotations

import json
from pathlib import Path
from typing import List


DATA_DIR = Path(__file__).resolve().parent / "data"
TODO_FILE = DATA_DIR / "todo.json"


def _ensure_todo_file() -> None:
    """Create data directory and todo file if missing."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if not TODO_FILE.exists():
        TODO_FILE.write_text("[]", encoding="utf-8")


def _load_tasks() -> List[str]:
    """Read tasks safely from todo.json."""
    _ensure_todo_file()
    try:
        raw_text = TODO_FILE.read_text(encoding="utf-8")
        if not raw_text.strip():
            # Auto-heal accidental empty file edits.
            _save_tasks([])
            return []
        data = json.loads(raw_text)
        if isinstance(data, list):
            return [str(task).strip() for task in data if str(task).strip()]
    except (json.JSONDecodeError, OSError):
        _save_tasks([])
    return []


def _save_tasks(tasks: List[str]) -> None:
    """Write tasks safely to todo.json."""
    _ensure_todo_file()
    TODO_FILE.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def add_task(task: str) -> str:
    """Add a task if it does not already exist."""
    task = task.strip()
    if not task:
        return "I could not add the task because it is empty."

    tasks = _load_tasks()
    lower_tasks = {t.lower() for t in tasks}

    if task.lower() in lower_tasks:
        return f"Task already exists: '{task}'."

    tasks.append(task)
    _save_tasks(tasks)
    return f"Added task: '{task}'."


def update_task(old_task: str, new_task: str) -> str:
    """Update an existing task with new text."""
    old_task = old_task.strip()
    new_task = new_task.strip()

    if not old_task or not new_task:
        return "I need both the old task and new task to update."

    tasks = _load_tasks()
    lookup = {task.lower(): idx for idx, task in enumerate(tasks)}

    old_key = old_task.lower()
    new_key = new_task.lower()

    if old_key not in lookup:
        return f"Task not found: '{old_task}'."
    if new_key in lookup and old_key != new_key:
        return f"Cannot update because '{new_task}' already exists."

    index = lookup[old_key]
    tasks[index] = new_task
    _save_tasks(tasks)
    return f"Updated task: '{old_task}' -> '{new_task}'."


def delete_task(task: str) -> str:
    """Delete a task if found."""
    task = task.strip()
    if not task:
        return "I need a task name to delete."

    tasks = _load_tasks()
    for existing in tasks:
        if existing.lower() == task.lower():
            tasks.remove(existing)
            _save_tasks(tasks)
            return f"Deleted task: '{existing}'."

    return f"Task not found: '{task}'."


def list_tasks() -> str:
    """Return all tasks in a readable format."""
    tasks = _load_tasks()
    if not tasks:
        return "Your to-do list is currently empty."

    lines = [f"{idx}. {task}" for idx, task in enumerate(tasks, start=1)]
    return "Here are your tasks:\n" + "\n".join(lines)
