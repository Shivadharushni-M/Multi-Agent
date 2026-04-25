"""Core AI agent logic using local Ollama model."""

from __future__ import annotations

import json
import os
import re
from typing import Any, Dict

import requests

from memory import get_all_memories, save_memory, search_memory
from tools import add_task, delete_task, list_tasks, update_task


SYSTEM_PROMPT = """
You are a Voice-Based AI Assistant.

Your responsibilities are:
1. Manage the user's To-Do list using tools
2. Remember important personal information
3. Recall past important events
4. Respond naturally in conversation

Use tools whenever task management is needed:
- add_task
- update_task
- delete_task
- list_tasks

Use memory functions whenever important personal facts are shared:
- save_memory
- search_memory
- get_all_memories

Be concise, helpful, conversational, and accurate.
Only save important long-term memories, not temporary casual messages.
"""


ROUTER_PROMPT = """
You are an intent router for a voice assistant.
Analyze the user input and return ONLY valid JSON (no markdown).

Allowed actions:
- add_task (args: {"task": "..."})
- update_task (args: {"old_task": "...", "new_task": "..."})
- delete_task (args: {"task": "..."})
- list_tasks (args: {})
- save_memory (args: {"info": "..."})
- search_memory (args: {"query": "..."})
- get_all_memories (args: {})
- chat (args: {"message": "..."})

Rules:
1. Use add/update/delete/list actions for to-do management.
2. Use save_memory only when user asks to remember important personal facts.
3. Use search_memory/get_all_memories for recall questions.
4. Use chat for normal conversation and anything outside tools.
5. If information is missing for a tool call, use action=chat and ask a clarification.

Required output format:
{"action":"<one action>", "args": { ... }}
"""


class VoiceAIAgent:
    """Voice assistant agent with tool calling and memory."""

    def __init__(self, model: str = "mistral", ollama_url: str = "http://127.0.0.1:11434") -> None:
        self.model = model
        self.ollama_url = os.getenv("OLLAMA_URL", ollama_url).rstrip("/")

    def _call_ollama_chat(self, messages: list[dict[str, str]], format_json: bool = False) -> str:
        """Call Ollama chat endpoint and return text response."""
        payload: Dict[str, Any] = {
            "model": self.model,
            "messages": messages,
            "stream": False,
        }
        if format_json:
            payload["format"] = "json"

        response = requests.post(
            f"{self.ollama_url}/api/chat",
            json=payload,
            timeout=60,
        )
        response.raise_for_status()
        data = response.json()
        return data["message"]["content"].strip()

    def _route_intent(self, user_text: str) -> Dict[str, Any]:
        """Use LLM reasoning to pick action and arguments."""
        messages = [
            {"role": "system", "content": ROUTER_PROMPT.strip()},
            {"role": "user", "content": user_text},
        ]
        try:
            raw = self._call_ollama_chat(messages, format_json=True)
        except requests.RequestException:
            # If Ollama is offline, fallback to chat path so handle_input can
            # return a clear friendly error message instead of crashing.
            return {"action": "chat", "args": {"message": user_text}}

        try:
            parsed = json.loads(raw)
            if not isinstance(parsed, dict):
                raise ValueError("Router output is not a JSON object.")
            action = str(parsed.get("action", "chat"))
            args = parsed.get("args", {})
            if not isinstance(args, dict):
                args = {}
            routed = {"action": action, "args": args}
            if routed["action"] == "chat":
                # Safety fallback: keep LLM-first behavior, but avoid missing
                # obvious command-style requests from voice transcription.
                return self._fallback_rule_route(user_text, routed)
            return routed
        except (json.JSONDecodeError, ValueError):
            return self._fallback_rule_route(user_text, {"action": "chat", "args": {"message": user_text}})

    def _fallback_rule_route(self, user_text: str, default_route: Dict[str, Any]) -> Dict[str, Any]:
        """Fallback parser for clear command phrases when LLM routing is uncertain."""
        text = user_text.strip()
        lower = text.lower()

        # List tasks
        if re.search(r"\b(list|show|display|what are)\b.*\b(task|tasks|to[- ]?do)\b", lower):
            return {"action": "list_tasks", "args": {}}

        # Delete task: "delete buy milk", "remove task groceries"
        delete_match = re.match(r"^(delete|remove)\s+(task\s+)?(.+)$", lower)
        if delete_match:
            return {"action": "delete_task", "args": {"task": text[delete_match.start(3):].strip()}}

        # Update task: "update old to new", "change old to new"
        update_match = re.match(r"^(update|change)\s+(.+?)\s+(to|with|into)\s+(.+)$", lower)
        if update_match:
            old_start = update_match.start(2)
            old_end = update_match.end(2)
            new_start = update_match.start(4)
            old_task = text[old_start:old_end].strip()
            new_task = text[new_start:].strip()
            return {"action": "update_task", "args": {"old_task": old_task, "new_task": new_task}}

        # Add task: "add buy groceries", "add task buy groceries"
        add_match = re.match(r"^(add)\s+(task\s+)?(.+)$", lower)
        if add_match:
            return {"action": "add_task", "args": {"task": text[add_match.start(3):].strip()}}

        # Memory save cues
        if re.search(r"\b(remember|my birthday is|my exam is|my meeting is)\b", lower):
            return {"action": "save_memory", "args": {"info": text}}

        # Memory recall cues
        if re.search(r"\b(when is|do you remember|what do you remember)\b", lower):
            return {"action": "search_memory", "args": {"query": text}}

        return default_route

    def _chat_response(self, user_text: str) -> str:
        """Generate conversational response with memory context."""
        memory_context = get_all_memories()
        task_context = list_tasks()
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT.strip()},
            {
                "role": "system",
                "content": f"Current memory context:\n{memory_context}\n\nCurrent to-do context:\n{task_context}",
            },
            {"role": "user", "content": user_text},
        ]
        return self._call_ollama_chat(messages, format_json=False)

    def handle_input(self, user_text: str) -> str:
        """Route user text to tools, memory, or normal chat."""
        try:
            routed = self._route_intent(user_text)
            action = routed.get("action", "chat")
            args = routed.get("args", {})

            if action == "add_task":
                return add_task(str(args.get("task", "")))
            if action == "update_task":
                return update_task(str(args.get("old_task", "")), str(args.get("new_task", "")))
            if action == "delete_task":
                return delete_task(str(args.get("task", "")))
            if action == "list_tasks":
                return list_tasks()
            if action == "save_memory":
                return save_memory(str(args.get("info", "")))
            if action == "search_memory":
                return search_memory(str(args.get("query", "")))
            if action == "get_all_memories":
                return get_all_memories()

            # Default fallback for chat or unknown action.
            return self._chat_response(str(args.get("message", user_text)))
        except requests.RequestException:
            return (
                "I could not connect to Ollama. Please make sure Ollama is running "
                "and the model is installed."
            )
        except Exception as exc:
            return f"Something went wrong: {exc}"
