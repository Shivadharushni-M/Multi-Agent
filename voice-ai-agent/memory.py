"""Simple long-term memory store for important user facts."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List


DATA_DIR = Path(__file__).resolve().parent / "data"
MEMORY_FILE = DATA_DIR / "memory.json"


def _ensure_memory_file() -> None:
    """Create data directory and memory file if missing."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if not MEMORY_FILE.exists():
        MEMORY_FILE.write_text("[]", encoding="utf-8")


def _load_memories() -> List[Dict[str, str]]:
    """Read memories safely from JSON."""
    _ensure_memory_file()
    try:
        data = json.loads(MEMORY_FILE.read_text(encoding="utf-8"))
        if isinstance(data, list):
            cleaned: List[Dict[str, str]] = []
            for item in data:
                if isinstance(item, dict) and "info" in item:
                    cleaned.append({"info": str(item["info"]).strip()})
            return [m for m in cleaned if m["info"]]
    except (json.JSONDecodeError, OSError):
        pass
    return []


def _save_memories(memories: List[Dict[str, str]]) -> None:
    """Write memories safely to JSON."""
    _ensure_memory_file()
    MEMORY_FILE.write_text(json.dumps(memories, indent=2), encoding="utf-8")


def save_memory(info: str) -> str:
    """Save a new memory if it is not duplicate."""
    info = info.strip()
    if not info:
        return "I could not save an empty memory."

    memories = _load_memories()
    existing = {entry["info"].lower() for entry in memories}
    if info.lower() in existing:
        return "I already remember that."

    memories.append({"info": info})
    _save_memories(memories)
    return f"I will remember this: '{info}'."


def get_all_memories() -> str:
    """Return all saved memories in readable form."""
    memories = _load_memories()
    if not memories:
        return "I do not have any important memories saved yet."

    lines = [f"{idx}. {item['info']}" for idx, item in enumerate(memories, start=1)]
    return "Here is what I remember:\n" + "\n".join(lines)


def search_memory(query: str) -> str:
    """Search memories using simple keyword matching."""
    query = query.strip().lower()
    if not query:
        return get_all_memories()

    memories = _load_memories()
    matches = [item["info"] for item in memories if query in item["info"].lower()]

    if not matches:
        return f"I could not find any memory related to '{query}'."

    lines = [f"{idx}. {text}" for idx, text in enumerate(matches, start=1)]
    return "I found these related memories:\n" + "\n".join(lines)
