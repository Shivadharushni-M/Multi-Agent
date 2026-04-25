# Voice-Based AI Agent with Memory and Tool Calling

This project is a beginner-friendly voice assistant built in Python for college demos and assignments.
It uses a **local free LLM with Ollama** (no OpenAI API, no paid key), supports voice interaction, manages to-do tasks, and stores important user memories.

## Features

- Voice input from microphone (Speech-to-Text)
- Voice output using offline TTS (`pyttsx3`)
- Local LLM reasoning via Ollama (`mistral` recommended)
- Tool-based to-do CRUD operations:
  - Add task
  - Update task
  - Delete task
  - List tasks
- Personal memory system:
  - Save important facts
  - Search recalled information
  - View all memories
- Continuous assistant loop until user says `exit`, `quit`, or `stop`

## Tech Stack

- **Language:** Python
- **LLM:** Ollama (local), model: `mistral` (or `llama3`, `phi3`)
- **Speech-to-Text:** `SpeechRecognition`
- **Text-to-Speech:** `pyttsx3` (offline)
- **Storage:** JSON files in `data/`
- **IDE:** Cursor

## Project Structure

```text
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

## Installation

### 1) Clone or open project

Open this folder in Cursor.

### 2) Create virtual environment

```bash
python -m venv .venv
```

Activate it:

- **Windows (PowerShell):**
  ```bash
  .venv\Scripts\Activate.ps1
  ```
- **Windows (CMD):**
  ```bash
  .venv\Scripts\activate.bat
  ```

### 3) Install Python dependencies

```bash
pip install -r requirements.txt
```

> Note for Windows: If `PyAudio` installation fails, install a compatible wheel or use:
> `pip install pipwin` then `pipwin install pyaudio`.

### 4) Install and start Ollama

Install Ollama from [https://ollama.com](https://ollama.com)

Pull model:

```bash
ollama pull mistral
```

Run Ollama service/app so `http://localhost:11434` is available.

## Run the Assistant

```bash
python main.py
```

You will see:

```text
Voice AI Agent started. Say 'exit', 'quit', or 'stop' to end.
```

Speak commands through your microphone.

## Example Voice Commands

### To-Do Tool Commands

- "Add buy groceries"
- "Update buy milk to buy bread"
- "Delete gym task"
- "Show my tasks"

### Memory Commands

- "Remember my birthday is June 5"
- "Remember my exam is next Monday"
- "When is my birthday?"
- "Do you remember my exam?"

### Normal Chat

- "How are you?"
- "Give me study motivation"

## Demo Instructions (College Viva Friendly)

1. Start Ollama and verify model is installed.
2. Run `python main.py`.
3. Show voice input and printed transcript (`User:` / `Assistant:`).
4. Demonstrate tool calls:
   - add, list, update, delete tasks.
5. Demonstrate memory:
   - save birthday/exam info, then recall it.
6. Ask one normal conversational question.
7. Say `exit` to close gracefully.

## How It Works

1. `voice.py` listens to microphone and converts speech to text.
2. `agent.py` sends user text to Ollama:
   - First, an LLM router decides action (`tool`, `memory`, or `chat`).
   - Then corresponding function runs from `tools.py` or `memory.py`.
   - If no tool is needed, assistant replies normally using LLM chat.
3. `main.py` prints and speaks assistant response.
4. `data/todo.json` and `data/memory.json` persist data.

## Notes

- This project is fully local for LLM inference through Ollama.
- No OpenAI API key is used.
- Keep microphone permissions enabled in your OS.

## License

Use this project for learning, demos, and academic submissions.
