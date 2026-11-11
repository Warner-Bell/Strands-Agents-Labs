# Lab 1: Getting Started with Strands Agents

> **📍 IMPORTANT**: All labs should be run from the `/labs` root directory, not from within individual lab folders. The virtual environment (`strands-venv`) lives in `/labs` and is shared across all labs.

## Technical Breakdown

This lab contains two scripts that demonstrate basic Strands agent usage. Here's how they work:

### How It Connects to Bedrock/Claude

The connection happens in one line:
```python
agent = Agent()
```

When you create an `Agent()` with no arguments, Strands automatically:
1. Uses **AWS Bedrock** as the model provider
2. Defaults to **Claude 3.7 Sonnet** as the model
3. Reads AWS credentials from your environment (via `~/.aws/credentials`, environment variables, or IAM role)

### Connection Flow
```
Your script → Strands SDK → AWS Bedrock API → Claude model → Response
```

### Key Code Components

**Imports**
```python
from strands import Agent          # The SDK's main class
from dotenv import load_dotenv     # Loads .env file into environment
```

**Environment Setup**
```python
load_dotenv()                      # Load AWS creds from .env file
agent = Agent()                    # Create agent → connects to Bedrock
```

**Calling the Agent**
```python
response = agent(user_input)       # Send prompt to Claude via Bedrock
print(f"{response}")               # AgentResult converts to string via f-string
```

The `agent()` call:
1. Sends your prompt to AWS Bedrock
2. Bedrock routes it to Claude
3. Claude generates a response
4. Returns an `AgentResult` object (convert to string with f-string)

### Files in This Lab

| File | Purpose |
|------|---------|
| `basic_agent.py` | Simple agent with predefined test queries |
| `interactive_agent.py` | Interactive chat loop with conversation tracking |
| `challenge_agent.py` | Fill-in-the-blank exercise to build a "Study Buddy" agent |

---

## Overview
This lab introduces you to the basics of Strands Agents, including installation, basic setup, and creating your first agent.

## Learning Objectives
- Install Strands Agents framework
- Understand the basic architecture
- Create and run your first agent
- Test different interaction patterns

## Prerequisites
- Python 3.10 or higher
- Basic Python knowledge
- Terminal/command line access
- AWS CLI configured (for default Bedrock usage)


## Step-by-Step Walkthrough

### Step 1: Environment Setup (If Not Already Done)

**IMPORTANT**: Run these commands from the `/labs` root directory, not from within lab-01.

1. Navigate to labs root (if you're in lab-01):
   ```bash
   cd ..  # Go back to /labs directory
   ```

2. Create virtual environment (ONE TIME ONLY):
   ```bash
   python3 -m venv strands-venv
   ```

3. Activate virtual environment:
   ```bash
   # Linux/macOS/WSL
   source strands-venv/bin/activate
   
   # Windows
   strands-venv\Scripts\activate
   ```
   
   You'll see `(strands-venv)` at the start of your prompt when active.
   
   **Note**: Once activated, both `python` and `python3` point to the same interpreter inside the venv. The labs use `python` for running scripts since it works consistently across all platforms.

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   
   This installs all required packages for Lab 1:
   - `strands-agents` - Core framework
   - `strands-agents-tools` - Built-in tools
   - `boto3` - AWS SDK
   - `python-dotenv` - Environment variable management

5. Set up environment variables (optional):
   ```bash
   cp .env.example .env
   # Edit .env with your AWS credentials if using Bedrock
   ```
   
   **Note**: If you've already configured AWS CLI (`aws configure`), skip this step. Strands automatically uses credentials from `~/.aws/credentials`.

### Step 2: Basic Agent Creation

**What this demonstrates:** Running pre-defined queries through an agent to see how it responds to different questions. This shows you the basic request-response flow and how agents use their training knowledge.

**First, open and review the file:** `lab-01-getting-started/basic_agent.py`

Study the code to understand how the agent is created and used before running it.

**Run from the /labs root directory:**

```bash
python lab-01-getting-started/basic_agent.py
```

**What you'll see:**
- Agent processes three test queries about AI, ML, and NLP
- Colored output showing queries and responses
- How long each response takes
- The agent using its training knowledge to answer

### Step 3: Interactive Mode

**What this demonstrates:** A chat loop where you can have a back-and-forth conversation with the agent. This shows how agents maintain context across multiple exchanges.

**First, open and review the file:** `lab-01-getting-started/interactive_agent.py`

Study the code to understand the interactive loop pattern before running it.

**Run from the /labs root directory:**

```bash
python lab-01-getting-started/interactive_agent.py
```

**What you'll see:**
- A prompt where you can type your own questions
- Agent remembers previous messages in the conversation
- Type "quit" to exit the chat
- Real-time responses to your queries

**Try asking:**
- "What is machine learning?"
- "Can you explain that in simpler terms?" (tests context memory)
- "Give me an example" (tests follow-up understanding)

## Expected Outcomes
After completing this lab, you should be able to:
- Create a basic Strands agent
- Understand the agent response flow
- Run interactive conversations
- Troubleshoot basic setup issues

## Step 4: Learn to Build Your Own Agent

Now that you've seen agents in action, let's build one from scratch using the Python interactive shell.

### Part A: Interactive Python Shell Practice

**Start the Python shell:**
```bash
# Make sure your venv is activated (you should see (strands-venv) in your prompt)
python3
```

You'll see the Python prompt `>>>`. Now type each command one at a time and press Enter after each line. Wait for `>>>` to return before beginning next command.

**Build a basic agent step-by-step:**
```python
# Type this and press Enter:
>>> from strands import Agent

# Type this and press Enter:
>>> agent = Agent()

# Type this and press Enter (the agent will process your query):
>>> response = agent("What is artificial intelligence?")

# This statement is only needed in a script:
>>> print(response)

# Try another question:
>>> response = agent("Explain machine learning in simple terms")
>>> print(response)
```

**Note:** The `>>>` is the Python prompt (don't type it). Just type what comes after it. Each line executes immediately when you press Enter.

**Build an interactive loop:**

This is a multi-line code block. Python will show `...` for continuation lines (don't type the `...`, it appears automatically).

```python
>>> while True:
...     user_input = input("You: ")
...     if user_input.lower() == "quit":
...         break
...     print("Agent: ", end="")
...     _ = agent(user_input)
...     print()
...

# Now the loop is running! Type questions, then type "quit" to exit
```

**Exit Python shell when done:**
```python
>>> exit()
```

### Part B: Save Your Work as a Script

Now save what you just built as a reusable script:

```bash
# Create a new file
nano lab-01-getting-started/my_first_agent.py
```

**Type this into the file:**
```python
from strands import Agent

# Create agent
agent = Agent()

# Interactive loop
print("Chat with your agent (type 'quit' to exit)")

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    print("Agent: ", end="")
    agent(user_input)  # Response streams automatically
    print()  # Newline after response

print("Goodbye!")
```

**Save and run it:**
```bash
# Save: Ctrl+O, Enter, Ctrl+X (in nano)
# Or use your preferred text editor

# Run your script
python lab-01-getting-started/my_first_agent.py
```

**What You Just Learned:**
- How to import and create a Strands agent
- How to send queries to the agent
- How to build an interactive chat loop
- How to save your code as a reusable script

---

## 🏆 Challenge Exercise

**Objective**: Build a "Study Buddy" agent from scratch

**Skills Tested**:
- Importing the Strands Agent class
- Loading environment variables
- Creating an agent with a custom system prompt
- Running the agent with user input

**Instructions**:
1. Open `lab-01-getting-started/challenge_agent.py` in your editor
2. Replace all `_____` blanks with correct code
3. Follow the hints in the comments
4. Save the file
5. Run to test your solution:
   ```bash
   python lab-01-getting-started/challenge_agent.py
   ```
6. Compare with `basic_agent.py` if stuck

## Next Steps
Proceed to Lab 2 to learn about creating specialized agents with system prompts.
