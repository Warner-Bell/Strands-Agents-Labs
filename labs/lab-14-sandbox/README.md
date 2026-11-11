# Lab 14: Sandboxed Execution

## Overview

This is a **new lab added in the 2026 update**. It covers the SDK's
`Sandbox` abstraction: giving an agent a safe execution environment for
shell commands, code execution, and file I/O, without exposing your host
machine to model-generated commands.

**Duration**: 45 minutes

## Learning Objectives

- Understand why running agent-generated shell commands/code directly on
  your host is risky, and what a Sandbox does about it
- Configure `DockerSandbox` against a running container
- Understand the auto-vended `sandbox_shell` and `sandbox_file_editor` tools
- Drive a sandbox directly from your own code (outside the agent loop) to
  seed fixtures and verify results

## Prerequisites

- Completed Lab 4 (tool integration)
- Docker installed and running locally
- `strands-agents>=1.54.0`

## Technical Breakdown

### Why a Sandbox?

An agent is most useful when it can take real actions - but an agent that
can run arbitrary shell commands or execute model-generated code directly
on your host is a serious security risk. A `Sandbox` decouples the
agent's core loop (which stays on your trusted infrastructure) from
execution (which happens in an isolated backend):

```
Agent runtime (your infra): agent loop, model calls, hooks, state
        │  sandbox_shell / sandbox_file_editor tool calls
        ▼
Sandbox (execution environment you provision): Docker container, SSH host, ...
```

### Configuring a Sandbox

```python
from strands import Agent
from strands.sandbox.docker import DockerSandbox

sandbox = DockerSandbox(container="agent-workspace", working_dir="/workspace")
agent = Agent(sandbox=sandbox)

# sandbox_shell and sandbox_file_editor are auto-registered - no extra
# tool wiring needed
agent("List all files inside the current directory")
```

Built-in `Sandbox` backends (core SDK):
- **`DockerSandbox`** - executes via `docker exec` against an already-running container (Strands does not create it for you)
- **`SshSandbox`** - executes over SSH against a remote host (key-based auth only)

### Strands Shell (a lighter-weight alternative)

> **Added in the 2026 update.** [Strands Shell](https://strandsagents.com/docs/user-guide/shell/)
> is a *separate* package (`pip install strands-shell`) - not the same as
> the core SDK's `DockerSandbox`. It's a Bourne-compatible shell that runs
> **entirely in-process** (ships grep, sed, jq, curl, find, etc. without
> fork/exec or raw syscalls), with sub-millisecond startup and **no
> container or remote host required**.

```python
import strands_shell

shell = strands_shell.Shell(
    binds=[strands_shell.Bind("/my/project", "/workspace", mode="copy")],
    # allowed_urls=["https://api.example.com/"],
    # credentials=[strands_shell.Cred("https://api.example.com/", env_var="API_TOKEN")],
)
result = shell.run("grep -rn TODO /workspace")   # Output(stdout, stderr, status)
print(result.stdout)
```

Isolation is declarative: only bound directories exist inside the sandbox,
private network ranges are blocked by default, and secrets are injected
per-URL at request time (the agent never holds them). To hand it to an
agent with zero binding code, run it as an **MCP server** and connect via
`MCPClient` (Lab 10):

```bash
uvx strands-shell --mcp   # exposes shell / read_file / write_file / list_dir tools
```

**When to use which:**
- **Strands Shell** — fast, lightweight, no Docker; a great default for
  safe filesystem/command/HTTP access, and it layers cleanly into deploy
  environments like AgentCore Runtime's isolated microVM.
- **`DockerSandbox` / `SshSandbox`** — when you specifically need OS-level
  container isolation or execution on a remote host.

### Driving a Sandbox Directly

Useful for seeding fixtures before an agent run, or verifying results
after one. Note: unlike calling the agent itself (which stays a plain
synchronous call), `Sandbox.write_text()` / `Sandbox.execute()` /
`Sandbox.read_text()` are **async methods** - calling a sandbox directly
(outside the agent loop) needs `await` inside an `asyncio` context
(verified: calling them without `await` returns an un-awaited coroutine
instead of a result and raises `AttributeError`):

```python
import asyncio

async def seed_and_verify():
    await sandbox.write_text("/workspace/input.csv", "id,value\n1,42\n")
    agent("Summarize /workspace/input.csv and write the summary to /workspace/out.txt")
    result = await sandbox.execute("cat /workspace/out.txt")
    print(result.exit_code, result.stdout)

asyncio.run(seed_and_verify())
```

### Files in This Lab

| File | Purpose |
|------|---------|
| `sandbox_agent.py` | `DockerSandbox`: seeding/verifying files, running agent commands inside a container |
| `strands_shell_sandbox.py` | Strands Shell: an in-process sandbox alternative (no Docker), driven directly |

## Step-by-Step Walkthrough

### Step 1: Start a Container

The `python:3.12-slim` base image has no `/workspace` directory by
default, so it must be created before targeting it with `-w` (verified:
`docker run ... -w /workspace python:3.12-slim sleep infinity` fails with
`workdir "/workspace" does not exist on container ...`):

```bash
docker run -d --name agent-workspace python:3.12-slim sh -c "mkdir -p /workspace && sleep infinity"
```

### Step 2: Run the Sandbox Agent

**First, open and review the file:** `lab-14-sandbox/sandbox_agent.py`

**Run from the /labs root directory:**
```bash
python lab-14-sandbox/sandbox_agent.py
```

**What you'll see:**
- The agent listing files, reading a seeded CSV, computing a sum, and
  writing a summary file - entirely inside the container
- A final check, run directly through `sandbox.execute()` from outside
  the agent, confirming the file exists inside the container (not on
  your host)

### Step 3: Clean Up

```bash
docker rm -f agent-workspace
```

### Step 4: Try Strands Shell (no Docker required)

```bash
pip install strands-shell
python lab-14-sandbox/strands_shell_sandbox.py
```

This drives an in-process sandbox directly (bind a dir, run `grep`, read/
write files) with no container and no model credentials needed — a good
contrast to the Docker-based `sandbox_agent.py`.

## Key Concepts

- **Isolation boundary**: the agent process and the sandbox are separate;
  only execution operations (`execute`, `read_file`, `write_file`, ...)
  cross that boundary.
- **Auto-vended tools**: `sandbox_shell` and `sandbox_file_editor` appear
  automatically once `sandbox=...` is set. If you register your own tool
  with the same name, the SDK skips vending its version - a way to
  enforce stricter policy (e.g. read-only shell access).
- **Streaming**: `execute_streaming()` / `execute_code_streaming()` yield
  output chunks as they're produced, useful for long-running commands
  like test suites or builds.

## Expected Outcomes

- Run an agent that can execute shell commands and edit files safely
- Understand when to reach for a Sandbox vs. a plain custom tool
- Seed and verify sandbox state from outside the agent loop

## Completion

🎉 You've completed Lab 14! **Next:** Continue to
[Lab 15: Plugins & Interventions](../lab-15-plugins-interventions/README.md)
to learn about packaging tools, hooks, and prompt guidance together.
