# Lab 10: MCP Server Integration

## Technical Breakdown

This lab demonstrates how to connect agents to external data sources using the Model Context Protocol (MCP).

### What is MCP?

MCP (Model Context Protocol) is a standard for connecting AI models to external tools and data sources:

```
┌─────────────────────────────────────────────────────────────┐
│                     Strands Agent                            │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                   MCP Client                         │    │
│  └──────────────────────┬──────────────────────────────┘    │
└─────────────────────────┼───────────────────────────────────┘
                          │ MCP Protocol
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                     MCP Server                               │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │ AWS Docs    │  │ Database    │  │ Custom API  │         │
│  │ Server      │  │ Server      │  │ Server      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
└─────────────────────────────────────────────────────────────┘
```

### Why MCP?

| Without MCP | With MCP |
|-------------|----------|
| Custom integration for each data source | Standardized protocol |
| Tight coupling | Loose coupling |
| Hard to swap data sources | Easy to swap servers |
| Complex tool definitions | Auto-discovered tools |

### Available MCP Servers

| Server | Purpose | Command |
|--------|---------|---------|
| **AWS Documentation** | Search AWS docs | `uvx awslabs.aws-documentation-mcp-server@latest` |
| **Filesystem** | Read/write files | `uvx mcp-server-filesystem` |
| **GitHub** | Repository operations | `uvx mcp-server-github` |
| **Postgres** | Database queries | `uvx mcp-server-postgres` |

### Key Code Components

**Connecting to an MCP Server (current recommended pattern)**

The SDK's `MCPClient` supports the Python context-manager protocol.
Using `with mcp_client:` instead of calling `.start()` / `.stop()`
manually guarantees the underlying stdio subprocess is torn down even if
an exception is raised while the agent is running - the same reason you'd
use `with open(...):` instead of manual `open()`/`close()`.

```python
from strands import Agent
from strands.tools.mcp import MCPClient
from mcp import StdioServerParameters, stdio_client

# Create MCP client (does not start the server yet)
mcp_client = MCPClient(
    lambda: stdio_client(
        StdioServerParameters(
            command="uvx",
            args=["awslabs.aws-documentation-mcp-server@latest"],
        )
    )
)

# Everything that touches the connection goes inside the `with` block
with mcp_client:
    tools = mcp_client.list_tools_sync()
    agent = Agent(tools=tools)
    agent("How do I create an S3 bucket?")
# Server is automatically stopped here, even on error
```

**Older imperative pattern (still supported, but prefer the context manager above)**
```python
mcp_client.start()
tools = mcp_client.list_tools_sync()
agent = Agent(tools=tools)
# ... must remember to call mcp_client.stop() in a finally block
```

### Files in This Lab

| File | Purpose |
|------|---------|
| `mcp_agent.py` | Agent connected to AWS Documentation MCP server |
| `challenge_mcp.py` | Fill-in-the-blank exercise for MCP integration |
| `challenge_mcp_solution.py` | Complete solution for the challenge exercise |

---

## Overview

Learn to extend agent capabilities by connecting to MCP (Model Context Protocol) servers for external data access.

## Learning Objectives

- Understand MCP architecture and benefits
- Connect agents to MCP servers
- Use auto-discovered tools from MCP
- Build agents with external data access

## Prerequisites

- Completed Labs 1-9
- `uvx` installed (Python package runner)
- Understanding of client-server architecture

## Step-by-Step Walkthrough

### Step 1: Verify MCP Dependencies

```bash
# Check if uvx is available
uvx --version

# Check if mcp is installed
pip list | grep mcp
```

### Step 2: Run the MCP Agent

**What this demonstrates:** Connecting agents to external data sources via Model Context Protocol (MCP). Shows automatic tool discovery and integration with documentation servers.

**First, open and review the file:** `lab-10-mcp-integration/mcp_agent.py`

Study how MCPClient is created, started, and how tools are discovered.

**Run from the /labs root directory:**
```bash
python lab-10-mcp-integration/mcp_agent.py
```

**What you'll see:**
- MCP server starting and connecting
- Tools automatically discovered from the server
- Agent using MCP tools to search AWS documentation
- Real-time documentation retrieval

**Try these queries:**
- "How do I create an S3 bucket?"
- "What are Lambda best practices?"
- "Explain VPC networking"
- "How do I set up CloudWatch alarms?"

## Key Concepts

- **MCP Client**: Connects to MCP servers
- **MCP Server**: Provides tools and data access
- **Tool Discovery**: Automatic tool registration
- **Stdio Transport**: Communication via stdin/stdout

## MCP Server Types

1. **Documentation Servers** - Search docs (AWS, MDN, etc.)
2. **Database Servers** - Query databases
3. **API Servers** - Connect to REST/GraphQL APIs
4. **Filesystem Servers** - File operations

## Step 5: Learn to Build MCP-Connected Agents

Build an agent connected to an MCP server using the Python interactive shell.

### Part A: Interactive Python Shell Practice

**Start the Python shell:**
```bash
python3
```

**Connect to an MCP server:**
```python
# Import required modules
>>> from strands import Agent
>>> from strands.tools.mcp import MCPClient
>>> from mcp import StdioServerParameters, stdio_client

# Create MCP client (AWS Documentation server) - not started yet
>>> mcp_client = MCPClient(
...     lambda: stdio_client(
...         StdioServerParameters(
...             command="uvx",
...             args=["awslabs.aws-documentation-mcp-server@latest"]
...         )
...     )
... )

# Enter the context manager to start the server
>>> mcp_client.__enter__()

# Get available tools
>>> tools = mcp_client.list_tools_sync()
>>> print(f"Available tools: {len(tools)}")

# Create agent with MCP tools
>>> agent = Agent(tools=tools)

# Test it
>>> print("Agent: ", end="")
>>> _ = agent("How do I create an S3 bucket?")
>>> print()

# Clean up
>>> mcp_client.__exit__(None, None, None)
>>> exit()
```
(In a real script, always prefer `with mcp_client: ...` over calling
`__enter__`/`__exit__` directly - see `mcp_agent.py` for the full pattern.)

### Part B: Save Your MCP Agent

```bash
nano lab-10-mcp-integration/my_mcp_agent.py
```

**Type this:**
```python
from strands import Agent
from strands.tools.mcp import MCPClient
from mcp import StdioServerParameters, stdio_client

# Create MCP client
mcp_client = MCPClient(
    lambda: stdio_client(
        StdioServerParameters(
            command="uvx",
            args=["awslabs.aws-documentation-mcp-server@latest"]
        )
    )
)

# Use the context manager so the server is always cleaned up
with mcp_client:
    tools = mcp_client.list_tools_sync()

    agent = Agent(
        system_prompt="You are an AWS documentation assistant.",
        tools=tools
    )

    print(f"MCP Agent Ready with {len(tools)} tools!\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() == "quit":
            break
        response = agent(user_input)
        print(f"Agent: {response}\n")
```

**Run from the /labs root directory:**
```bash
python lab-10-mcp-integration/my_mcp_agent.py
```

**What You Just Learned:**
- How to connect agents to MCP servers
- How to discover and use MCP tools
- How to build data-connected agents
- MCP architecture and benefits

---

## 🏆 Challenge Exercise

Test your knowledge by completing the challenge file:

1. **Open the challenge file:** `labs/lab-10-mcp-integration/challenge_mcp.py`
2. **Fill in the blanks** (replace `_____` with correct code)
3. **Save the file**
4. **Run from the /labs root directory:**
```bash
python lab-10-mcp-integration/challenge_mcp.py
```

**Objective**: Build an agent that uses MCP for AWS documentation search

**Skills Tested**:
- Creating MCPClient instances
- Starting MCP servers
- Discovering and using MCP tools
- Building agents with external data

## Expected Outcomes

- Connect agents to MCP servers
- Use auto-discovered tools
- Build data-connected agents
- Understand MCP architecture

## Completion

🎉 Congratulations! You've completed Lab 10 of 12.

**Skills Mastered:**
- ✅ MCP architecture and benefits
- ✅ Connecting agents to MCP servers
- ✅ Auto-discovered tool integration
- ✅ External data access patterns

**Next:** Continue to [Lab 11: Guardrails & Safety](../lab-11-guardrails/README.md) to learn about agent safety controls.
