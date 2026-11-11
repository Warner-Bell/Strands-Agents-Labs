# Lab 4: Tool Integration

## Technical Breakdown

This lab demonstrates how to extend agent capabilities with **tools** - functions the agent can call to interact with external systems or perform computations.

### The Agentic Loop

When you give an agent tools, it enters an **agentic loop**:
1. Agent receives your query
2. Agent decides if it needs a tool
3. Agent calls the tool with appropriate parameters
4. Agent receives tool output
5. Agent formulates final response (may loop back to step 2)

```
User Query → Agent → [Need tool?] → Tool Call → Tool Result → Agent → Response
                         ↑                                        |
                         └────────────────────────────────────────┘
```

### Using Built-in Tools

```python
from strands import Agent
from strands_tools import http_request

agent = Agent(
    system_prompt="You are a weather assistant.",
    tools=[http_request]  # Agent can now make HTTP requests
)

# Agent will automatically call http_request when needed
response = agent("What's the weather in Seattle?")
```

### Creating Custom Tools

Use the `@tool` decorator to create custom tools:

```python
from strands import Agent, tool

@tool
def fahrenheit_to_celsius(fahrenheit: float) -> dict:
    """
    Convert temperature from Fahrenheit to Celsius.
    
    Args:
        fahrenheit: Temperature in Fahrenheit degrees
        
    Returns:
        Dictionary with conversion result
    """
    celsius = (fahrenheit - 32) * 5/9
    return {"celsius": round(celsius, 2), "fahrenheit": fahrenheit}

agent = Agent(tools=[fahrenheit_to_celsius])
response = agent("Convert 98.6°F to Celsius")  # Agent calls your tool
```

### Tool Requirements

For the agent to use your tool correctly:
1. **Type hints**: Parameters must have type annotations (`fahrenheit: float`)
2. **Docstring**: Describes what the tool does and its parameters
3. **Return value**: Structured data the agent can interpret

### Key Code Components

**Combining Multiple Tools**
```python
from strands import Agent, tool
from strands_tools import http_request

@tool
def fahrenheit_to_celsius(fahrenheit: float) -> dict:
    """Convert F to C"""
    return {"celsius": (fahrenheit - 32) * 5/9}

@tool
def celsius_to_fahrenheit(celsius: float) -> dict:
    """Convert C to F"""
    return {"fahrenheit": (celsius * 9/5) + 32}

agent = Agent(
    system_prompt="You are a temperature assistant.",
    tools=[
        fahrenheit_to_celsius,
        celsius_to_fahrenheit,
        http_request  # Can also fetch weather data
    ]
)
```

**What Happens Behind the Scenes**
```python
# When you ask: "What's the weather in Seattle?"
# 1. Agent recognizes it needs external data
# 2. Agent calls: http_request(url="https://api.weather.com/...")
# 3. Tool returns JSON weather data
# 4. Agent formats data into human-readable response
```

### Files in This Lab

| File | Purpose |
|------|---------|
| `weather_agent.py` | Uses `http_request` tool to fetch weather data from APIs |
| `temperature_converter.py` | Custom `@tool` functions for temperature conversion |
| `challenge_tools.py` | Fill-in-the-blank exercise to build unit converter tools |
| `challenge_tools_solution.py` | Complete solution for the challenge exercise |

---

## Overview
Learn to extend agent capabilities with tools including HTTP requests, custom Python functions, and combining multiple tools.

## Learning Objectives
- Understand the agentic loop with tools
- Use built-in HTTP request tools
- Create custom Python tools with `@tool` decorator
- Combine multiple tools effectively

## Prerequisites
- Completed Labs 1-3
- Basic understanding of APIs and HTTP
- Python function development skills

## Step-by-Step Walkthrough

### Step 1: Built-in HTTP Request Tool

**What this demonstrates:** How agents use the built-in HTTP request tool to fetch external data from APIs. Shows the agentic loop where the model decides when to call tools.

**First, open and review the file:** `lab-04-tool-integration/weather_agent.py`

Study how the http_request tool is imported and passed to the Agent.

**Run from the /labs root directory:**
```bash
python lab-04-tool-integration/weather_agent.py
```

**What you'll see:**
- Agent recognizes it needs external weather data
- Automatically calls HTTP request tool with appropriate parameters
- Processes API response and formats it for humans
- Natural language query becomes API call

**Try asking:**
- "What's the weather in Seattle?"
- "Get weather forecast for New York"
- "Is it raining in London?"

### Step 2: Custom Python Tools

**What this demonstrates:** Creating your own custom tools with the @tool decorator. Shows how to extend agent capabilities with domain-specific functions.

**First, open and review the file:** `lab-04-tool-integration/temperature_converter.py`

Study the @tool decorator, docstrings, type hints, and return structure.

**Run from the /labs root directory:**
```bash
python lab-04-tool-integration/temperature_converter.py
```

**What you'll see:**
- Agent using custom temperature conversion tools
- How docstrings help the agent understand tool purpose
- Type hints guiding parameter usage
- Agent deciding which tool to use (F to C or C to F)

**Try asking:**
- "Convert 98.6°F to Celsius"
- "What is 0°C in Fahrenheit?"
- "Is 25°C hot or cold?"

## Key Concepts
- **Agentic Loop**: Model decides when to use tools
- **Tool Registration**: Making tools available via `tools=[]` parameter
- **Type Hints**: Required for agent to understand parameters
- **Docstrings**: Agent reads these to understand tool purpose

## Custom Tool Template
```python
@tool
def my_custom_tool(param1: str, param2: int = 10) -> dict:
    """
    Brief description of what this tool does.
    
    Args:
        param1: Description of first parameter
        param2: Description of second parameter (default: 10)
        
    Returns:
        Dictionary with results
    """
    # Your logic here
    return {"result": "value"}
```

## Expected Outcomes
- Create agents that interact with external systems
- Build custom tools for specific needs
- Understand how agents decide to use tools
- Compose complex multi-tool workflows

## Step 4: Learn to Build Custom Tools

Build your own custom tools using the Python interactive shell.

### Part A: Interactive Python Shell Practice

**Start the Python shell:**
```bash
python3
```

**Create a custom tool:**
```python
# Import Agent and tool decorator
>>> from strands import Agent, tool

# Create a simple calculator tool
>>> @tool
... def add_numbers(a: float, b: float) -> dict:
...     """Add two numbers together.
...     
...     Args:
...         a: First number
...         b: Second number
...     
...     Returns:
...         Dictionary with the sum
...     """
...     return {"result": a + b, "operation": "addition"}

# Create agent with the tool
>>> agent = Agent(tools=[add_numbers])

# Test it
>>> print("Agent: ", end="")
>>> _ = agent("What is 25 plus 37?")
>>> print()

# Exit
>>> exit()
```

### Part B: Save Your Custom Tool Agent

```bash
nano lab-04-tool-integration/my_calculator.py
```

**Type this:**
```python
from strands import Agent, tool

@tool
def add_numbers(a: float, b: float) -> dict:
    """Add two numbers together."""
    return {"result": a + b}

@tool
def multiply_numbers(a: float, b: float) -> dict:
    """Multiply two numbers together."""
    return {"result": a * b}

# Create agent with tools
agent = Agent(
    system_prompt="You are a helpful calculator assistant.",
    tools=[add_numbers, multiply_numbers]
)

print("Calculator Agent Ready!\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    response = agent(user_input)
    print(f"Agent: {response}\n")
```

**Run it:**
```bash
python lab-04-tool-integration/my_calculator.py
```

**What You Just Learned:**
- How to create custom tools with @tool decorator
- How to write proper docstrings for tools
- How to return structured data from tools
- How agents automatically decide when to use tools

---

## 🏆 Challenge Exercise

**Objective**: Build a "Unit Converter" agent with custom tools

**Skills Tested**:
- Creating custom tools with the @tool decorator
- Writing proper docstrings for tool discovery
- Returning structured data from tools
- Integrating multiple tools into an agent

**Instructions**:
1. Open `lab-04-tool-integration/challenge_tools.py` in your editor
2. Create distance and weight conversion tools
3. Replace all `_____` blanks with correct code
4. Save the file
5. Run to test your custom tools:
   ```bash
   python lab-04-tool-integration/challenge_tools.py
   ```
6. Compare with `temperature_converter.py` if stuck

## Next Steps
Proceed to Lab 5 to learn about AWS service integration.
