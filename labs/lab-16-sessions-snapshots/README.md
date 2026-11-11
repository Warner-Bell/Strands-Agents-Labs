# Lab 16: Sessions & Snapshots

## Overview

This is a **new lab added in the 2026 update**, covering the SDK's native
persistence primitives: **Session Management** (automatic, hands-off
persistence across restarts) and **Snapshots** (manual, fine-grained
checkpointing, rollback, and branching).

**Duration**: 60 minutes

## Learning Objectives

- Use `SnapshotSessionManager` (the SDK's recommended path for new single
  agents) for automatic, atomic-blob persistence across restarts
- Know when to use the message-log `FileSessionManager` instead (multi-agent
  Graph/Swarm orchestrators)
- Understand what a session captures vs. what Lab 9's memory captures
- Take and restore manual snapshots for checkpoint/rollback workflows
- Branch a conversation into multiple independent continuations from the
  same starting point
- Serialize a snapshot to disk and restore it in a brand-new process

## Prerequisites

- Completed Lab 1 (basic agents)
- Completed Lab 9 (Memory) - useful for contrasting sessions vs. memory

## Technical Breakdown

### Sessions vs. Snapshots vs. Memory (Lab 9)

| | Scope | Control | Use when |
|---|-------|---------|----------|
| **Session Management** | Full conversation + agent state | Automatic - the framework saves/restores for you | You want hands-off persistence across restarts |
| **Snapshots** | Whatever fields you choose | Manual - you decide when to capture/restore | Checkpointing, rollback, branching, undo |
| **Memory (Lab 9)** | Extracted facts, independent of any one conversation | Automatic extraction or explicit tool calls | Recalling facts about a user across many different conversations |

### Session Management: two families

The SDK ships two families of session manager. Pick based on whether
you're persisting a single agent or a multi-agent orchestrator:

| Family | Class | Persists | Use for |
|--------|-------|----------|---------|
| **Snapshot** (recommended for new single agents) | `SnapshotSessionManager` | Whole agent as one atomic versioned blob per lifecycle event | Single agents; doubles as a checkpointing mechanism |
| **Message-log** | `FileSessionManager` / `S3SessionManager` | Each message individually to a repository layout | Multi-agent Graph/Swarm orchestrators (SnapshotSessionManager can't persist those) |

**Recommended: `SnapshotSessionManager`** (persists through the unified `Storage` primitive):

```python
from strands import Agent
from strands.session import SnapshotSessionManager
from strands.storage import LocalFileStorage

session_manager = SnapshotSessionManager(
    "user-123",
    storage=LocalFileStorage(base_dir="./.snapshot_sessions"),
    save_latest_on="invocation",  # or "message" | "trigger"
)
agent = Agent(session_manager=session_manager)
agent("Hello!")  # whole agent snapshotted automatically
```

Swap `LocalFileStorage` for `S3Storage` in production - same manager,
different backend. A `snapshot_trigger` callback can also append
immutable, time-ordered checkpoints for time-travel restore. Note:
`SnapshotSessionManager` is **single-agent only** - it raises
`NotImplementedError` if attached to a Graph or Swarm.

**Message-log: `FileSessionManager`** (needed for multi-agent orchestrators):

```python
from strands import Agent
from strands.session.file_session_manager import FileSessionManager

session_manager = FileSessionManager(session_id="user-123", storage_dir="./sessions")
agent = Agent(session_manager=session_manager)
agent("Hello!")  # each message persisted individually
```

For production/distributed deployments, swap in `S3SessionManager`
(same `Agent`-level API, S3-backed storage - requires
`s3:PutObject`/`GetObject`/`DeleteObject`/`ListBucket` permissions on the
target bucket).

### Snapshots

```python
snapshot = agent.take_snapshot(preset="session")  # messages, state, ...
agent("Continue the conversation...")
agent.load_snapshot(snapshot)  # rewind to the earlier point
```

Field selection resolves as `preset -> include -> exclude`:

```python
agent.take_snapshot(include=["messages", "state"])              # no preset
agent.take_snapshot(preset="session", include=["system_prompt"])  # preset + extra
agent.take_snapshot(preset="session", exclude=["interrupt_state"]) # preset minus a field
```

Snapshots are plain JSON-serializable objects - persist them anywhere:

```python
import json
from strands import Snapshot

with open("snapshot.json", "w") as f:
    json.dump(snapshot.to_dict(), f)

restored = Snapshot.from_dict(json.load(open("snapshot.json")))
new_agent.load_snapshot(restored)
```

### Files in This Lab

| File | Purpose |
|------|---------|
| `snapshot_session_agent.py` | **Recommended** automatic persistence via `SnapshotSessionManager` - run it twice to see it work |
| `session_agent.py` | Message-log automatic persistence via `FileSessionManager` (needed for multi-agent orchestrators) - run it twice |
| `snapshot_agent.py` | Manual checkpoint/rollback, branching, and disk serialization with `agent.take_snapshot()` |

## Step-by-Step Walkthrough

### Step 1: Run the Recommended Snapshot Session Example Twice

```bash
python lab-16-sessions-snapshots/snapshot_session_agent.py
python lab-16-sessions-snapshots/snapshot_session_agent.py
```

The first run starts fresh and tells the agent something to remember.
The second run restores from the latest snapshot and asks the agent to
recall it - purely from persisted state, no memory tools involved.

To reset, delete `lab-16-sessions-snapshots/.snapshot_sessions/`.

### Step 1b: Run the Message-Log Session Example Twice

```bash
python lab-16-sessions-snapshots/session_agent.py
python lab-16-sessions-snapshots/session_agent.py
```

Same behavior, but using the message-log `FileSessionManager` - the
family you'd use for a multi-agent Graph/Swarm orchestrator. To reset,
delete `lab-16-sessions-snapshots/.sessions/`.

### Step 2: Run the Manual Snapshot Example

```bash
python lab-16-sessions-snapshots/snapshot_agent.py
```

**What you'll see:**
- A checkpoint taken before a (simulated) bad analysis step, then a
  rollback that discards it
- Two independent branches (formal vs. casual tone) created from the same
  branch point
- A snapshot serialized to `lab16_snapshot.json` and restored into a
  brand-new `Agent` instance, simulating a new process

## Multi-Agent Sessions (preview)

Session management also works with `Graph`/`Swarm` orchestrators from
Lab 6 - a session manager attached to a `Graph` persists orchestrator
state (node statuses, results) across restarts, though it does not
persist each individual agent's full conversation history:

```python
from strands.multiagent import GraphBuilder
from strands.session.file_session_manager import FileSessionManager

session_manager = FileSessionManager(session_id="multi-agent-session")
builder = GraphBuilder()
# ... add_node / add_edge as in Lab 6 ...
graph = builder.build()
result = graph("Research and write about AI", session_manager=session_manager)
```

## Expected Outcomes

- Persist agent conversations across process restarts with zero manual
  save/load code
- Implement checkpoint/rollback for multi-step agent workflows
- Branch a conversation into independent alternatives
- Serialize and restore agent state across processes

## Completion

🎉 You've completed Lab 16! **Next:** Continue to
[Lab 17: Bidirectional Streaming / Voice Agents](../lab-17-bidirectional-streaming/README.md)
to build real-time voice-enabled agents.
