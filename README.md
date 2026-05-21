# 🤖 Kaji Agent

A conversational AI chatbot with **persistent memory**, built with [LangGraph](https://github.com/langchain-ai/langgraph) and [LangChain](https://github.com/langchain-ai/langchain).

## Features

- **Persistent Memory** — Conversations are saved to a local SQLite database and survive across restarts
- **Conversation Threads** — Maintain multiple isolated conversations using thread IDs
- **Built-in Tools** — Calculator, date/time utilities available to the agent
- **Dual Interface** — Interactive CLI and Streamlit web UI
- **Streaming Support** — Built on LangGraph's streaming architecture
- **Configurable** — Swap models, adjust system prompts, add custom tools

## Quick Start

### 1. Install

```bash
# Clone the repo
git clone https://github.com/Kaji20/KajiBootcamp.git
cd KajiBootcamp

# Create a virtual environment
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
# .venv\Scripts\activate   # Windows

# Install dependencies
pip install -e ".[dev]"
```

### 2. Configure

```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
```

### 3. Run

**CLI Mode:**

```bash
kaji-agent                    # Start with a new thread
kaji-agent --thread my-chat   # Continue a specific conversation
```

**Web UI (Streamlit):**

```bash
streamlit run app.py
```

## Architecture

```
agent/
├── config.py    # Configuration & environment variables
├── graph.py     # LangGraph agent definition (nodes, edges, state)
├── memory.py    # SQLite checkpointer for persistent memory
├── tools.py     # Agent tools (calculator, datetime, etc.)
└── cli.py       # Interactive command-line interface

app.py           # Streamlit web UI
tests/           # Test suite
```

### How It Works

The agent is built as a **LangGraph state machine** with two nodes:

1. **Chatbot Node** — Calls the LLM with the conversation history + system prompt
2. **Tools Node** — Executes tool calls requested by the LLM

Memory is handled by LangGraph's **checkpoint system**, backed by SQLite. Each conversation thread gets its own isolated history that persists across sessions.

```
User Input → [Chatbot Node] → (needs tool?) → [Tools Node] → [Chatbot Node] → Response
                  ↑                                                    ↓
                  └──────────── SQLite Memory (per thread) ────────────┘
```

## Configuration

| Variable | Default | Description |
|---|---|---|
| `OPENAI_API_KEY` | *(required)* | Your OpenAI API key |
| `OPENAI_MODEL` | `gpt-4o-mini` | Model to use |
| `MEMORY_DB_PATH` | `checkpoints/memory.db` | SQLite database path |

## Adding Custom Tools

Add new tools in `agent/tools.py`:

```python
from langchain_core.tools import tool

@tool
def my_tool(param: str) -> str:
    """Description of what this tool does.

    Args:
        param: What this parameter is for
    """
    return f"Result for {param}"
```

Then add the tool to the `ALL_TOOLS` list in the same file.

## Development

```bash
# Run tests
pytest

# Lint
ruff check .

# Format
ruff format .
```

## License

MIT
