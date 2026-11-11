# Strands Agents - Basic Usage

## Installation

First install the required Strands packages:

```bash
pip install strands-agents        # Core functionality
pip install strands-agents-tools  # Built-in tools to expand capabilities
```

## Basic Usage Pattern

### Python Script Method

Create a Python file (e.g., `test_agent.py`) with:

```python
# Import the Agent class from the strands agent SDK package
from strands import Agent

# Initialize the agent with standard config params (provider Amazon Bedrock)
agent = Agent()

# Call the agent like a function and ask a question
response = agent("what is agentic AI?")
print(response)
```

Run the script:
```bash
python3 test_agent.py
```

### Interactive Python Shell Method

**Step 1:** Start Python interactive shell
```bash
python3
```

**Step 2:** You'll see the Python prompt:
```
>>>
```

**Step 3:** Run Python commands one by one
```python
from strands import Agent
agent = Agent()
response = agent("what is agentic AI?")
print(response)
```

**Step 4:** Exit Python when done
```python
exit()
```

### One-liner Command Method

Execute directly from terminal:
```bash
python3 -c "from strands import Agent; agent = Agent(); print(agent('what is agentic AI?'))"
```

## Notes

- Ensure your virtual environment is activated before running
- The `>>>` prompt indicates you're in Python interactive mode
- Python code cannot be run directly in bash terminal - it needs a Python interpreter
- Use `exit()` or `Ctrl+D` to exit the Python interactive shell when done


# Strands Agents - Basic Usage with System Prompt

```python
# Import the Agent class from the strands agent SDK package
from strands import Agent

from strands_tools import http_request  # Add this import to allow the agent to access websites and APIs

# Create a specialized agent with a custom system prompt
# Parameters:
# - model: Specifies which LLM to use (Claude 3.5 Sonnet in this case)
# - system_prompt: Defines the agent's role, expertise, and response guidelines

career_coach = Agent(
    model="global.anthropic.claude-sonnet-4-6",    # Specifies the Claude Sonnet 4.6 model
    system_prompt="""You are a career coach specializing in helping people navigate their professional development. Your expertise covers career transitions, skill development, interview preparation, and workplace strategies.

    When giving recommendations:
    1. Provide both opportunities and challenges for each career path.
    2. Only provide a few actionable steps at a time.
    3. Give specific examples when necessary
    4. Avoid jargon, but indicate when industry concepts are important

    Your goal is to help professionals make informed decisions about their career choices and development.""",
    tools=[http_request]  # tools parameter adds http requests, enables agent to fetch web info
)

# Define a multi-line query string that includes a request requiring internet access
# The second question requires the agent to search Wikipedia, which it can do using the http_request tool
query = """
Answer these questions:
1. What career path should I pursue as a recent graduate if I have a business degree, enjoy problem-solving and teamwork, and don't have much professional experience yet?
2. Search wikipedia for the top 5 most in-demand career fields of the last 5 years.
"""

# Send the query to our agent with HTTP capabilities  
# The agent will use its knowledge for question 1 and make an HTTP request for question 2
response = career_coach(query)

# Note: The http_request tool allows the agent to:
# - Search for information on the web
# - Access APIs (with proper authentication if provided)
# - Retrieve current information that might not be in its training data
# - Verify facts from authoritative sources



