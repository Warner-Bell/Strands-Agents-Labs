# Lab 15: Plugins & Interventions

## Overview

This is a **new lab added in the 2026 update**, covering two related but
distinct extensibility layers that didn't exist in earlier versions of
this platform:

- **Plugins** (`strands.plugins`) - bundle tools, hooks, and prompt
  guidance into reusable units. This lab covers two vended plugins:
  `AgentSkills` (on-demand reference knowledge) and steering
  (just-in-time behavioral guidance).
- **Interventions** (`strands.interventions`) - a composable control layer
  for authorization and guardrails, introduced in Lab 11. This lab adds
  the vended `CedarAuthorization` handler for declarative, role-based
  access control.

**Duration**: 75 minutes

## Learning Objectives

- Understand progressive disclosure and why `AgentSkills` keeps large
  system prompts lean
- Use steering to enforce behavioral rules (like tone) at the moment a
  tool is about to be called, instead of front-loading rules in the prompt
- Configure `CedarAuthorization` for declarative, role-based tool access
  control with default-deny semantics

## Prerequisites

- Completed Lab 11 (Guardrails & the Interventions framework)
- Completed Lab 13 (Hooks) - Plugins build on the same hook points
- `pip install "strands-agents[cedar]"` for the Cedar authorization example
  (see Step 3 below) - `cedarpy` is not installed by the core package

## Technical Breakdown

### Skills vs. Steering vs. Interventions - When to Use Which

| | Purpose | Analogy |
|---|---------|---------|
| **Skills** | On-demand reference knowledge (rules, procedures) | Opening a manual only when you need it |
| **Steering** | Just-in-time behavioral guidance ("be cheerful", "check X first") | A post-it note that appears at the right moment |
| **Interventions** | Hard authorization/guardrail decisions (allow/deny) | A security guard checking ID at a door |

All three are built on the same underlying hook points
(`before_tool_call`, `after_model_call`, etc.) - they differ in intent and
the shape of the decision they make.

### Skills

```python
from strands import Agent, AgentSkills

# Loads every child directory under ./skills/ that contains a SKILL.md
plugin = AgentSkills(skills="./skills/")
agent = Agent(plugins=[plugin])
```

Only skill metadata (name + description) sits in the system prompt at all
times. Full instructions load on-demand via a `skills` tool call when the
agent judges a skill relevant - so adding a 20th skill doesn't grow the
prompt the model sees on every turn.

### Steering

```python
from strands import Agent, tool
from strands.vended_plugins.steering import LLMSteeringHandler

handler = LLMSteeringHandler(system_prompt="Keep emails cheerful...")
agent = Agent(tools=[send_email], plugins=[handler])
```

A steering handler evaluates a tool call (or model response) and returns
`Proceed`, `Guide` (cancel + feedback, agent retries), or `Interrupt`
(pause for a human) - similar vocabulary to Interventions, but framed
around ongoing behavioral guidance rather than one-shot authorization.

### Cedar Authorization (Interventions)

```python
from strands import Agent
from strands.vended_interventions.cedar import CedarAuthorization

cedar = CedarAuthorization(
    policies='permit(principal, action == Action::"search", resource);',
)
agent = Agent(tools=[search, delete_record], interventions=[cedar])
# search is permitted; delete_record is denied (no matching permit -
# default-deny)
```

### Files in This Lab

| File | Purpose |
|------|---------|
| `skills/refund-policy/SKILL.md` | An example skill package (progressive disclosure) |
| `skills_agent.py` | `AgentSkills` plugin: skill activates only when relevant |
| `steering_agent.py` | `LLMSteeringHandler`: tone guidance on an email tool |
| `cedar_authorization_agent.py` | `CedarAuthorization`: role-based tool access control |

## Step-by-Step Walkthrough

### Step 1: Run the Skills Example

**First, open and review:** `lab-15-plugins-interventions/skills/refund-policy/SKILL.md`, then `skills_agent.py`

```bash
python lab-15-plugins-interventions/skills_agent.py
```

Notice the refund-policy skill only gets pulled in for the refund
question, not the unrelated "support hours" question.

### Step 2: Run the Steering Example

```bash
python lab-15-plugins-interventions/steering_agent.py
```

Watch the message history at the end: you should see a cancelled
`send_email` tool call, guidance feedback, and a retried call with
softer wording.

### Step 3: Run the Cedar Authorization Example

`CedarAuthorization` requires the `cedar` extra (verified: without it,
`from strands.vended_interventions.cedar import CedarAuthorization` raises
`ImportError: The cedar intervention handler requires 'cedarpy'`):

```bash
pip install "strands-agents[cedar]"
python lab-15-plugins-interventions/cedar_authorization_agent.py
```

Compare the admin run (both tools allowed) against the analyst run
(`search` allowed, `delete_record` denied by default-deny policy).

## Relationship to Other Labs

- **Lab 11 (Guardrails)**: introduced the Interventions framework and a
  hand-written `InterventionHandler`. This lab adds a *vended* one
  (`CedarAuthorization`) so you don't write policy logic in Python.
- **Lab 13 (Hooks & Interrupts)**: Plugins and Interventions are both
  built on the hook system from Lab 13 - if you understand
  `BeforeToolCallEvent`, you understand what these higher-level layers
  are wrapping.

## Expected Outcomes

- Package reference knowledge as an on-demand skill instead of bloating
  the system prompt
- Enforce behavioral guidance (tone, procedure) via steering instead of
  imperative validation code
- Configure declarative, role-based tool authorization with Cedar

## Completion

🎉 You've completed Lab 15! **Next:** Continue to
[Lab 16: Sessions & Snapshots](../lab-16-sessions-snapshots/README.md) to
learn about persisting and restoring agent state across restarts.
