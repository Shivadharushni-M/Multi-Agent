# Voice-Based AI Agent with Memory & Tools

A voice-enabled AI assistant built using Python, Ollama, and local tool calling that can manage a To-Do list using CRUD operations and remember important past user interactions.

This project was built as part of the assignment:

**Build a Voice-Based AI Agent with Memory & Tools**

---

# About the Project

The goal of this project is to create an AI assistant that can:

* Accept voice input from the microphone
* Convert speech to text (Speech-to-Text)
* Understand user requests using an LLM
* Perform To-Do management using tools
* Store and recall important user memories
* Respond naturally using Text-to-Speech

The assistant intelligently decides whether to:

* Use To-Do tools (Add / Update / Delete / List)
* Save or recall memory
* Respond conversationally

This project focuses on simplicity, practical implementation, and real-world AI agent behavior using free local models.

---

# Features

## Voice Interaction

* Microphone-based voice input
* Speech-to-Text using `speech_recognition`
* Text-to-Speech using `pyttsx3`

## To-Do Management (CRUD)

Supports:

* Add task
* Update task
* Delete task
* List all tasks

Examples:

* “Add buy groceries”
* “Update buy milk to buy bread”
* “Delete gym task”
* “Show my tasks”

## Memory System

Stores and recalls important personal information such as:

* Birthdays
* Exams
* Meetings
* Preferences
* Important reminders

Examples:

* “Remember my exam is next Monday”
* “When is my exam?”
* “Do you remember my birthday?”

## Local Free LLM

Uses **Ollama** with a free local model like:

* Mistral (recommended)
* Llama 3
* Phi 3

No OpenAI API key required.

---

# Tech Stack

## Backend

* Python

## LLM

* Ollama (Local Free LLM)

## Speech-to-Text

* speech_recognition

## Text-to-Speech

* pyttsx3

## Storage

* JSON files

## Editor

* Cursor

---

# Project Structure

```text id="yq76w8"
voice-ai-agent/
│
├── main.py
├── agent.py
├── tools.py
├── memory.py
├── voice.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── data/
    ├── todo.json
    └── memory.json
```

---

# File Explanation

## main.py

Connects the full application flow.

Handles:

* listening to user voice
* sending input to agent
* receiving response
* speaking output
* continuous loop until exit

---

## agent.py

Core AI decision-making logic.

Responsible for:

* understanding user intent
* deciding tool usage
* memory storage/retrieval
* conversational replies

Contains the main system prompt.

---

## tools.py

Handles To-Do CRUD operations.

Functions:

* add_task()
* update_task()
* delete_task()
* list_tasks()

Stores data in:

```text id="zrkkjw"
data/todo.json
```

---

## memory.py

Handles memory management.

Functions:

* save_memory()
* get_all_memories()
* search_memory()

Stores data in:

```text id="9vzgmj"
data/memory.json
```

---

## voice.py

Handles voice input and output.

Functions:

* listen()
* speak()

Uses:

* speech_recognition
* pyttsx3

---

# Installation Guide

## Step 1 — Clone Repository

```bash id="9tn1kh"
git clone your-github-repo-link
cd voice-ai-agent
```

---

## Step 2 — Install Python

Make sure Python 3.10+ is installed.

Check:

```bash id="qzoh2q"
python --version
```

---

## Step 3 — Install Ollama

Download and install Ollama from:

https://ollama.com/

After installation, pull the recommended model:

```bash id="8yw15o"
ollama pull mistral
```

You can also use:

```bash id="r3xjrk"
ollama pull llama3
```

or

```bash id="lf0udj"
ollama pull phi3
```

---

## Step 4 — Install Dependencies

```bash id="pmjlwm"
pip install -r requirements.txt
```

---

## Step 5 — Run the Project

```bash id="y3bpp9"
python main.py
```

The assistant will start listening for voice commands.

---

# Example Commands

## To-Do Tool Commands

### Add Task

```text id="ff5ogk"
Add buy groceries
```

### Update Task

```text id="0a6mxv"
Update buy groceries to buy vegetables
```

### Delete Task

```text id="hmv8a9"
Delete buy vegetables
```

### List Tasks

```text id="52d3x3"
Show my tasks
```

---

## Memory Commands

### Save Memory

```text id="5uqj38"
Remember my exam is next Monday
```

### Recall Memory

```text id="jgm2d9"
When is my exam?
```

---

## Normal Conversation

```text id="k4g76s"
How are you today?
```

---

# System Prompt Logic

The assistant uses a strong system prompt to decide:

* when to use tools
* when to save memory
* when to recall memory
* when to respond normally

This improves:

* prompt quality
* function calling behavior
* natural conversation flow

instead of relying only on hardcoded if-else conditions.
