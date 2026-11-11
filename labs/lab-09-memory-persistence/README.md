# Lab 9: Memory & Persistence

> **2026 update:** this lab originally covered only the community
> `mem0_memory` tool. The current SDK also ships a first-class, native
> memory subsystem (`strands.memory.MemoryManager` + a `MemoryStore`) that
> needs zero infrastructure to prototype with. This lab now covers both -
> see `memory_native.py` for the native approach.

## Technical Breakdown

This lab demonstrates how to create agents that remember information across conversations, first using the community `mem0_memory` tool, then using the SDK's native `strands.memory` module.

### Why Memory Matters

Without memory, agents are stateless - they forget everything after each conversation:
- Can't remember user preferences
- Can't track conversation history
- Can't personalize responses
- Every interaction starts fresh

### Memory Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Strands Agent                            │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                  mem0_memory Tool                    │    │
│  │  ┌─────────┐  ┌──────────┐  ┌─────────┐            │    │
│  │  │  store  │  │ retrieve │  │  list   │            │    │
│  │  └────┬────┘  └────┬─────┘  └────┬────┘            │    │
│  └───────┼────────────┼─────────────┼──────────────────┘    │
└──────────┼────────────┼─────────────┼───────────────────────┘
           │            │             │
           ▼            ▼             ▼
┌─────────────────────────────────────────────────────────────┐
│                   Vector Database                            │
│              (OpenSearch / Local Storage)                    │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  user_123: "Prefers tea over coffee"                 │   │
│  │  user_123: "Works as a software engineer"            │   │
│  │  user_123: "Lives in Seattle"                        │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

### Memory Operations

| Operation | Purpose | Example |
|-----------|---------|---------|
| **store** | Save information for later | "Remember I prefer dark mode" |
| **retrieve** | Get relevant memories | "What are my preferences?" |
| **list** | Show all stored memories | "What do you know about me?" |

### Key Code Components

**Basic Memory Agent**
```python
from strands import Agent
from strands_tools import mem0_memory

agent = Agent(
    system_prompt="You are a personal assistant with memory.",
    tools=[mem0_memory]
)

# Store a memory
agent.tool.mem0_memory(
    action="store",
    content="User prefers tea over coffee",
    user_id="user_123"
)

# Retrieve relevant memories
memories = agent.tool.mem0_memory(
    action="retrieve",
    query="drink preferences",
    user_id="user_123"
)
```

### Native Memory (strands.memory)

As of the 2026 SDK, Strands ships a first-class memory subsystem that
doesn't require any third-party backend to get started:

```python
from strands import Agent
from strands.memory import MemoryManager
from strands.vended_memory_stores.test_memory_store import TestMemoryStore

# Zero-setup store, persists to ~/.strands/memory/notes.json by default
store = TestMemoryStore(name="notes", writable=True, extraction=True)

agent = Agent(memory_manager=MemoryManager(stores=[store], add_tool_config=True))
```

With `extraction=True`, the manager automatically distills facts from the
conversation and writes them to the store every few turns - the agent
doesn't need to explicitly call a "store" action the way `mem0_memory`
requires. Recall and prompt injection are on by default once a store is
attached.

**Three native stores, one interface** — swapping between them is a
one-line change to how you construct the store:

| Store | Backing | Best for |
|-------|---------|----------|
| `TestMemoryStore` | single JSON file, zero setup | prototyping, tests |
| `FileMemoryStore` | markdown files via the unified `Storage` layer (`./.strands/memory/<name>/`) | human-readable, diffable, persistent local memory |
| `BedrockKnowledgeBaseStore` | managed vector store | production-grade semantic search over large corpora |

```python
# FileMemoryStore: each memory is a markdown file you can open and diff
from strands import Agent
from strands.memory import MemoryManager
from strands.vended_memory_stores.file_memory_store import FileMemoryStore

store = FileMemoryStore(name="agent-memory")
agent = Agent(memory_manager=MemoryManager(stores=[store]))
```

(`memory_native.py` runs a direct `FileMemoryStore` add/search demo that
works even without model credentials, then an agent-driven
`TestMemoryStore` demo.)

| Aspect | `mem0_memory` (community tool) | `strands.memory` (native) |
|--------|-------------------------------|----------------------------|
| Package | `strands-agents-tools` | Built into `strands-agents` |
| Setup | Needs a vector store (e.g. OpenSearch) in production | Zero-setup local store for prototyping; managed store for production |
| Writing | Agent must call the tool explicitly | Automatic extraction, or an opt-in `add_memory` tool |
| Reading | Agent must call the tool explicitly | Automatic recall + prompt injection by default |

### Files in This Lab

| File | Purpose |
|------|---------|
| `memory_agent.py` | Personal assistant using the community `mem0_memory` tool |
| `memory_native.py` | Same idea using the SDK's native `strands.memory` module |
| `challenge_memory.py` | Fill-in-the-blank exercise for memory implementation |
| `challenge_memory_solution.py` | Complete solution for the challenge exercise |

---

## Overview

Learn to create agents that remember user information, preferences, and conversation context across sessions using the mem0_memory tool.

## Learning Objectives

- Understand agent memory architecture
- Implement memory storage and retrieval
- Create personalized agent experiences
- Manage user-specific memory contexts

## Prerequisites

- Completed Labs 1-8
- AWS OpenSearch (optional, for production)
- Understanding of vector databases (helpful)

## Step-by-Step Walkthrough

### Step 1: Verify Memory Dependencies

`strands_tools.mem0_memory` requires the `mem0` module, which is provided
by the `mem0ai` package on PyPI (verified: `from strands_tools import
mem0_memory` raises `ModuleNotFoundError: No module named 'mem0'` without
it - note the package name `mem0ai` differs from the import name `mem0`):

```bash
# Install if missing
pip install mem0ai

# Check if it's installed
pip list | grep mem0
```

### Step 2: Run the Memory Agent

**What this demonstrates:** Agents that remember information across conversations using the mem0_memory tool. Shows persistent storage and retrieval of user-specific data.

**First, open and review the file:** `lab-09-memory-persistence/memory_agent.py`

Study how the mem0_memory tool is configured and how memories are stored/retrieved.

**Run from the /labs root directory:**
```bash
python lab-09-memory-persistence/memory_agent.py
```

**What you'll see:**
- Agent stores information you tell it to remember
- Retrieves memories when you ask about them
- Maintains user-specific context
- Memories persist across sessions

**Try this sequence:**
1. "Remember that my favorite color is blue"
2. "What's my favorite color?" (tests retrieval)
3. "Remember I work as a data scientist"
4. "What do you know about me?" (tests multiple memories)
5. Exit and restart the agent
6. "What do you remember about me?" (tests persistence)

### Step 2b: Run the Native Memory Example

**What this demonstrates:** The same kind of persistent, personalized
agent, built on the SDK's native `strands.memory` module instead of the
community `mem0_memory` tool - with automatic extraction and recall
instead of explicit store/retrieve tool calls.

**Run from the /labs root directory:**
```bash
python lab-09-memory-persistence/memory_native.py
```

Look at `~/.strands/memory/demo_user_notes.json` after running it to see
the raw memory records the extraction step wrote to disk.

## Key Concepts

- **User ID**: Unique identifier to separate memories per user
- **Vector Storage**: Memories stored as embeddings for semantic search
- **Contextual Retrieval**: Agent retrieves relevant memories based on query

## Memory Best Practices

1. **Use meaningful user IDs** - Consistent identification across sessions
2. **Store structured information** - Clear, specific facts work best
3. **Retrieve before responding** - Check memories for context
4. **Don't over-store** - Quality over quantity

## Step 5: Learn to Build Memory-Enabled Agents

Build an agent with memory using the Python interactive shell.

### Part A: Interactive Python Shell Practice

**Start the Python shell:**
```bash
python3
```

**Create an agent with memory:**
```python
# Import Agent and memory tool
>>> from strands import Agent
>>> from strands_tools import mem0_memory

# Create memory-enabled agent
>>> agent = Agent(
...     system_prompt="You are a personal assistant that remembers user preferences.",
...     tools=[mem0_memory]
... )

# Store a memory
>>> print("Agent: ", end="")
>>> _ = agent("Remember that I prefer dark mode")
>>> print()

# Retrieve memory
>>> print("Agent: ", end="")
>>> _ = agent("What are my preferences?")
>>> print()

# Exit
>>> exit()
```

### Part B: Save Your Memory Agent

```bash
nano lab-09-memory-persistence/my_memory_agent.py
```

**Type this:**
```python
from strands import Agent
from strands_tools import mem0_memory

system_prompt = """
You are a personal assistant with memory.

When users tell you to remember something, store it.
When users ask what you remember, retrieve and list their information.
"""

agent = Agent(
    system_prompt=system_prompt,
    tools=[mem0_memory]
)

print("Memory Agent Ready!")
print("Try: 'Remember that I like coffee' or 'What do you know about me?'\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    response = agent(user_input)
    print(f"Agent: {response}\n")
```

**Run from the /labs root directory:**
```bash
python lab-09-memory-persistence/my_memory_agent.py
```

**What You Just Learned:**
- How to add memory capabilities to agents
- How to store and retrieve user information
- How to build personalized agent experiences
- Memory persistence across sessions

---

## 🏆 Challenge Exercise

Test your knowledge by completing the challenge file:

1. **Open the challenge file:** `labs/lab-09-memory-persistence/challenge_memory.py`
2. **Fill in the blanks** (replace `_____` with correct code)
3. **Save the file**
4. **Run from the /labs root directory:**
```bash
python lab-09-memory-persistence/challenge_memory.py
```

**Objective**: Build a "Personal Preferences" agent that remembers user settings

**Skills Tested**:
- Configuring mem0_memory tool
- Storing user preferences
- Retrieving relevant memories
- Building personalized responses

## Expected Outcomes

- Create agents with persistent memory
- Implement user-specific memory contexts
- Build personalized AI experiences
- Understand memory retrieval patterns

## Completion

🎉 Congratulations! You've completed Lab 9 of 12.

**Skills Mastered:**
- ✅ Agent memory architecture
- ✅ Memory storage and retrieval
- ✅ User-specific memory contexts
- ✅ Personalized agent experiences

**Next:** Continue to [Lab 10: MCP Integration](../lab-10-mcp-integration/README.md) to learn about Model Context Protocol servers.
