# Lab 6: Agent-to-Agent Communication

> **2026 update:** earlier versions of this lab described an "A2A protocol"
> using pseudocode (`primary_agent.delegate(..., to=employee_agent)`) that
> didn't correspond to any real Strands API - it was describing the *idea*
> of multi-agent delegation, not an actual SDK feature. This lab now covers
> three real, native multi-agent primitives: `Graph` (deterministic
> pipelines), `Swarm` (autonomous handoffs), and the actual A2A protocol
> (`A2AServer`/`A2AAgent`) for calling agents running in other processes.

## Technical Breakdown

This lab covers multi-agent systems using Strands' native `strands.multiagent` primitives.

### Multi-Agent Architecture

Instead of one agent doing everything, you create specialized agents that work together:

```
┌─────────────────┐
│  Primary Agent  │  ← User interacts with this
│  (Coordinator)  │
└────────┬────────┘
         │ delegates tasks
    ┌────┴────┐
    ↓         ↓
┌───────┐ ┌───────┐
│Agent A│ │Agent B│  ← Specialized workers
│(Data) │ │ (HR)  │
└───────┘ └───────┘
```

### Why Multi-Agent?

- **Specialization**: Each agent excels at one domain
- **Scalability**: Add new agents without changing existing ones
- **Maintainability**: Update one agent without affecting others
- **Parallel Processing**: Agents can work simultaneously

### Three Native Multi-Agent Patterns

Strands ships three built-in orchestration primitives in `strands.multiagent`,
each suited to a different kind of collaboration:

| Pattern | Class | Use when... | File |
|---------|-------|--------------|------|
| **Graph** | `GraphBuilder` / `Graph` | You know the exact dependency order ahead of time (e.g. research → write → edit) | `multi_agent_team.py` |
| **Swarm** | `Swarm` | You want agents to autonomously decide who should act next | `swarm_team.py` |
| **A2A** | `A2AServer` / `A2AAgent` | The specialist agent lives in a different process, container, or organization | `a2a_team.py` |

**Graph (deterministic pipeline)**
```python
from strands import Agent
from strands.multiagent import GraphBuilder

builder = GraphBuilder()
builder.add_node(research_agent, "research")
builder.add_node(writer_agent, "writer")
builder.add_edge("research", "writer")   # writer runs after research
graph = builder.build()

result = graph("Write about renewable energy")
print(result.status, result.node_history)
```

**Swarm (autonomous handoffs)**
```python
from strands import Agent
from strands.multiagent import Swarm

swarm = Swarm([researcher, writer, editor], entry_point=researcher)
result = swarm("Write a short article about electric vehicles")
# Agents call an auto-injected `handoff_to_agent` tool to pass control
# to whichever teammate they decide is best suited next.
```

**A2A (real cross-process protocol)**
```python
# Server process - exposes an agent over HTTP via the A2A protocol
from strands.multiagent.a2a import A2AServer
server = A2AServer(agent_factory=lambda context_id: Agent(...))
server.serve()

# Client process - calls the remote agent like a local one
from strands.agent.a2a_agent import A2AAgent
remote = A2AAgent(endpoint="http://127.0.0.1:9000")
result = remote("Calculate 12 factorial")
print(result.message)
```

Install the A2A extras before running `a2a_team.py`:
```bash
pip install 'strands-agents[a2a]'
```

### MCP Servers for Data Access

Agents often connect to MCP (Model Context Protocol) servers for data:

```
┌──────────────┐     ┌─────────────┐     ┌──────────────┐
│ Agent        │ ──→ │ MCP Server  │ ──→ │ Database/API │
│              │ ←── │             │ ←── │              │
└──────────────┘     └─────────────┘     └──────────────┘
```

### Key Concepts

**Agent Specialization** - the same idea applies to Graph, Swarm, and A2A:
each agent gets a narrow system prompt and (optionally) its own tools, and
the orchestration layer is what decides how work moves between them.
```python
# Employee data specialist
employee_agent = Agent(
    name="employee_data",
    system_prompt="You are an employee data specialist...",
    tools=[employee_database_tool]
)

# HR policy specialist
hr_agent = Agent(
    name="hr_policy",
    system_prompt="You are an HR policy expert...",
    tools=[policy_lookup_tool]
)

# Wire them into a Graph with a fixed order...
from strands.multiagent import GraphBuilder
builder = GraphBuilder()
builder.add_node(employee_agent, "employee")
builder.add_node(hr_agent, "hr")
builder.add_edge("employee", "hr")
graph = builder.build()

# ...or an "agents-as-tools" orchestrator that decides at runtime
@tool
def ask_employee_agent(question: str) -> str:
    """Ask the employee data specialist a question."""
    return str(employee_agent(question))

coordinator = Agent(
    system_prompt="You coordinate between specialists...",
    tools=[ask_employee_agent]
)
```

**Delegation Patterns**
- **Sequential (Graph)**: Agent A → Agent B → Agent C, order fixed by edges
- **Autonomous (Swarm)**: Agents decide handoffs themselves via `handoff_to_agent`
- **Agents-as-tools**: A coordinator agent calls specialist agents as regular `@tool` functions
- **Cross-process (A2A)**: A specialist agent runs in another process/service and is called via `A2AAgent`

### Files in This Lab

| File | Purpose |
|------|---------|
| `multi_agent_team.py` | Native `Graph` example: Research → Writer → Editor pipeline |
| `swarm_team.py` | Native `Swarm` example: agents autonomously hand off to each other |
| `a2a_team.py` | Real A2A protocol example: `A2AServer` + `A2AAgent` across processes |
| `challenge_multi_agent.py` | Fill-in-the-blank exercise for building a content team |
| `challenge_multi_agent_solution.py` | Complete solution for the challenge exercise |

---

## Overview
Learn to build multi-agent systems where specialized agents collaborate to solve complex problems using the A2A (Agent-to-Agent) protocol.

## Learning Objectives
- Understand A2A architecture and protocols
- Create specialized agents for different roles
- Implement agent delegation and coordination
- Build scalable multi-agent workflows

## Prerequisites
- Completed Labs 1-5
- Understanding of distributed systems concepts
- MCP server development experience (from Lab 4)

## Step-by-Step Walkthrough

### Step 1: Run the Graph-Based Multi-Agent Team Example

**What this demonstrates:** Multiple specialized agents working together on a complex task using a deterministic `Graph`. Shows how `GraphBuilder` handles orchestration and information flow between agents so you don't have to write that plumbing by hand.

**First, open and review the file:** `lab-06-agent-communication/multi_agent_team.py`

Study how each agent has a specialized system prompt, how `GraphBuilder.add_edge()` declares dependencies, and how `result.node_history` / `result.results` expose what each node produced.

**Run from the /labs root directory:**
```bash
python lab-06-agent-communication/multi_agent_team.py
```

**What you'll see:**
- Research Agent gathering facts about a topic
- Writer Agent transforming research into an article
- Editor Agent polishing the final content
- Information flowing between specialized agents via graph edges
- Each agent contributing its expertise

**Try different topics:**
- "The benefits of exercise"
- "How solar panels work"
- "The history of the internet"

### Step 1b: Run the Swarm Example

**What this demonstrates:** The same kind of task, but with agents deciding among themselves when to hand off, instead of following fixed edges.

**Run from the /labs root directory:**
```bash
python lab-06-agent-communication/swarm_team.py
```

Compare the `node_history` order it prints to the fixed order in the Graph
example - the Swarm's order is chosen by the agents at runtime and can vary
between runs.

### Step 1c: Run the Real A2A Example (optional, two terminals)

**What this demonstrates:** The actual Agent-to-Agent protocol - an agent
served over HTTP in one process, called from another as if it were local.

```bash
pip install 'strands-agents[a2a]'

# Terminal 1
python lab-06-agent-communication/a2a_team.py server

# Terminal 2 (while the server is running)
python lab-06-agent-communication/a2a_team.py client
```

## Architecture Overview

### Components
1. **Primary Agent**: Coordinator and user interface
2. **Secondary Agents**: Specialized workers
3. **MCP Servers**: Data access layer
4. **A2A Protocol**: Communication standard

### Example: Employee Management System
```
User Query: "What benefits is John eligible for?"
         ↓
┌─────────────────────┐
│   HR Coordinator    │
│      Agent          │
└──────────┬──────────┘
           │
     ┌─────┴─────┐
     ↓           ↓
┌─────────┐ ┌─────────┐
│Employee │ │Benefits │
│ Agent   │ │ Agent   │
└────┬────┘ └────┬────┘
     │           │
     ↓           ↓
┌─────────┐ ┌─────────┐
│Employee │ │Benefits │
│   MCP   │ │   MCP   │
│ Server  │ │ Server  │
└─────────┘ └─────────┘
```

## Key Concepts
- **Agent Specialization**: Each agent has specific expertise
- **Delegation Patterns**: When and how to delegate tasks
- **Context Preservation**: Maintaining information across agents
- **Error Handling**: Graceful failure in distributed systems

## When to Use Multi-Agent

| Scenario | Single Agent | Multi-Agent |
|----------|--------------|-------------|
| Simple Q&A | ✅ | Overkill |
| Domain expertise needed | ✅ | ✅ |
| Multiple data sources | Possible | ✅ Better |
| Complex workflows | Difficult | ✅ Easier |
| Team collaboration | ❌ | ✅ |

## Expected Outcomes
- Build multi-agent collaborative systems
- Understand A2A communication patterns
- Implement agent specialization strategies
- Handle distributed system challenges

## Step 4: Learn to Build Multi-Agent Systems

Build a simple multi-agent system using the Python interactive shell.

### Part A: Interactive Python Shell Practice

**Start the Python shell:**
```bash
python3
```

**Create specialized agents and wire them into a Graph:**
```python
# Import Agent and the Graph builder
>>> from strands import Agent
>>> from strands.multiagent import GraphBuilder

# Create a research agent
>>> researcher = Agent(
...     name="researcher",
...     system_prompt="You are a research specialist. Gather facts and data."
... )

# Create a writer agent
>>> writer = Agent(
...     name="writer",
...     system_prompt="You are a content writer. Transform research into engaging content."
... )

# Wire them into a two-node graph: researcher -> writer
>>> builder = GraphBuilder()
>>> builder.add_node(researcher, "research")
>>> builder.add_node(writer, "writer")
>>> builder.add_edge("research", "writer")
>>> graph = builder.build()

# Run the whole pipeline in one call - the SDK passes research's output
# to writer automatically
>>> result = graph("Research and write about the benefits of exercise")
>>> print(result.status)
>>> print(result.results["writer"].result)

# Exit
>>> exit()
```

### Part B: Save Your Multi-Agent System

```bash
nano lab-06-agent-communication/my_team.py
```

**Type this:**
```python
from strands import Agent
from strands.multiagent import GraphBuilder

# Create specialized agents
researcher = Agent(
    name="researcher",
    system_prompt="You are a research specialist. Provide factual information."
)

writer = Agent(
    name="writer",
    system_prompt="You are a content writer. Create engaging, readable content."
)

# Wire them into a Graph: researcher -> writer
builder = GraphBuilder()
builder.add_node(researcher, "research")
builder.add_node(writer, "writer")
builder.add_edge("research", "writer")
graph = builder.build()

print("Multi-Agent Team Ready!\n")

topic = input("Enter a topic to research and write about: ")

print("\n[Team working...]")
result = graph(f"Research and write a brief article about: {topic}")

print(f"\nResearch stage output:\n{result.results['research'].result[:200]}...\n")
print(f"Final Article:\n{result.results['writer'].result}")
```

**Run it:**
```bash
python lab-06-agent-communication/my_team.py
```

**What You Just Learned:**
- How to create specialized agents for different roles
- How `GraphBuilder` passes information between agents automatically
- How to orchestrate multi-agent workflows without hand-rolled plumbing
- Agent collaboration patterns

---

## 🏆 Challenge Exercise

**Objective**: Build a "Content Creation Team" with multiple agents

**Skills Tested**:
- Creating multiple specialized agents
- Designing agent communication patterns
- Orchestrating agent collaboration
- Combining agent outputs for comprehensive results

**Instructions**:
1. Open `lab-06-agent-communication/challenge_multi_agent.py` in your editor
2. Create Research, Writer, and Editor agents
3. Replace all `_____` blanks with correct code
4. Save the file
5. Run to see the team collaborate:
   ```bash
   python lab-06-agent-communication/challenge_multi_agent.py
   ```
6. Experiment with different topics

## Next Steps
Proceed to Lab 7 to learn about observability and evaluation.
