# Lab 13: Hooks & Interrupts

## Overview

This is a **new lab added in the 2026 update** to cover two closely
related SDK capabilities that didn't exist in earlier versions of this
training platform: **Hooks** (fine-grained interception of the agent
loop) and **Interrupts** (human-in-the-loop pause/resume, built on top of
hooks).

**Duration**: 60 minutes

## Learning Objectives

- Understand the difference between `callback_handler` (observe-only
  streaming) and `hooks` (observe *and* modify/cancel)
- Register hooks two ways: a single `add_hook()` callback, and a
  `HookProvider` bundling several related callbacks
- Cancel a tool call from inside a hook (`event.cancel_tool`)
- Raise an interrupt from a hook to pause the entire agent loop for human
  approval, and resume execution with the human's response

## Prerequisites

- Completed Labs 1-4 (basic agents, custom tools)
- `strands-agents>=1.54.0` (hooks and interrupts are core SDK features,
  not an optional extra)

## Technical Breakdown

### Hooks vs. Callbacks

| | `callback_handler` | Hooks |
|---|---|---|
| Purpose | Stream text/tool-use events for display | Intercept and modify agent behavior |
| Can cancel a tool call? | No | Yes (`event.cancel_tool = "..."`) |
| Can pause the whole loop? | No | Yes, via interrupts |
| Typed event objects? | No (loose `**kwargs`) | Yes (`BeforeToolCallEvent`, etc.) |
| Multiple independent subscribers? | One handler per agent | Any number, via `add_hook`/`hooks=[...]` |

### Registering Hooks

```python
from strands import Agent
from strands.hooks import BeforeToolCallEvent

def log_before_tool_call(event: BeforeToolCallEvent) -> None:
    print(f"About to call: {event.tool_use['name']}")

agent = Agent()
agent.add_hook(log_before_tool_call, BeforeToolCallEvent)
```

For bundling several related callbacks, implement `HookProvider`:

```python
from strands.hooks import BeforeToolCallEvent, AfterToolCallEvent, HookProvider, HookRegistry

class ToolCallAuditor(HookProvider):
    def register_hooks(self, registry: HookRegistry, **kwargs):
        registry.add_callback(BeforeToolCallEvent, self._before)
        registry.add_callback(AfterToolCallEvent, self._after)

    def _before(self, event: BeforeToolCallEvent) -> None: ...
    def _after(self, event: AfterToolCallEvent) -> None: ...

agent = Agent(hooks=[ToolCallAuditor()])
```

### Interrupts (Human-in-the-Loop)

An interrupt raised inside a hook pauses the *entire* agent loop, not
just the current step:

```python
def approve(self, event: BeforeToolCallEvent) -> None:
    if event.tool_use["name"] != "delete_files":
        return
    approval = event.interrupt("myapp-approval", reason={"paths": event.tool_use["input"]["paths"]})
    if approval.lower() != "y":
        event.cancel_tool = "User denied permission"
```

The caller resumes by responding to each interrupt by id:

```python
result = agent("delete some files")
while result.stop_reason == "interrupt":
    responses = [
        {"interruptResponse": {"interruptId": i.id, "response": input(f"{i.reason} (y/N): ")}}
        for i in result.interrupts
    ]
    result = agent(responses)
```

### Files in This Lab

| File | Purpose |
|------|---------|
| `hooks_agent.py` | Registering hooks two ways; cancelling a tool call from a hook |
| `interrupts_agent.py` | Pausing the agent loop for human approval, then resuming |

## Step-by-Step Walkthrough

### Step 1: Run the Hooks Example

**First, open and review the file:** `lab-13-hooks-interrupts/hooks_agent.py`

**Run from the /labs root directory:**
```bash
python lab-13-hooks-interrupts/hooks_agent.py
```

**What you'll see:**
- A logging hook printing every tool call before it runs
- A `ToolCallAuditor` blocking the `reverse_text` tool outright via `event.cancel_tool`
- A log of which tools actually executed

### Step 2: Run the Interrupts Example

**First, open and review the file:** `lab-13-hooks-interrupts/interrupts_agent.py`

**Run from the /labs root directory:**
```bash
python lab-13-hooks-interrupts/interrupts_agent.py
```

**What you'll see:**
- The agent pauses before deleting files and asks you to approve (y/N) in the terminal
- Approving lets the (simulated) deletion proceed; denying cancels the tool call with a message the model can react to

## Relationship to Other Labs

- **Lab 11 (Guardrails)**: the native Interventions framework builds on
  the same hook points (`before_tool_call`, `before_model_call`, etc.)
  but returns typed actions (`Proceed`/`Deny`/`Guide`/`Confirm`) instead
  of mutating the event directly. The vended `HumanInTheLoop` intervention
  wraps the exact interrupt/resume loop shown in `interrupts_agent.py`.
- **Lab 6 (Multi-Agent)**: interrupts propagate through nested `Graph`/
  `Swarm` nodes too - an interrupt raised deep inside a nested graph
  surfaces all the way up to the outermost caller.

## Expected Outcomes

- Register hooks without writing a `callback_handler`
- Cancel a tool call from inside a hook
- Implement a full interrupt/resume human-approval loop

## Completion

🎉 You've completed Lab 13! **Next:** Continue to
[Lab 14: Sandboxed Execution](../lab-14-sandbox/README.md) to learn about
running agent-generated code and shell commands in an isolated
environment.
