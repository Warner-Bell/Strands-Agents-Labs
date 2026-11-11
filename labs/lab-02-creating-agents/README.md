# Lab 2: Creating Specialized Agents

## Technical Breakdown

This lab demonstrates how **system prompts** transform a generic agent into a domain expert.

### The Key Difference: System Prompts

**Generic Agent** (no specialization):
```python
agent = Agent()  # Uses default behavior
```

**Specialized Agent** (with system prompt):
```python
system_prompt = """
You are a senior Agentic AI and AIOps expert with 10+ years of experience.
Provide exactly 3 specific recommendations or insights per query.
Include technical details and practical implementation guidance.
"""
ai_expert = Agent(system_prompt=system_prompt)
```

### How System Prompts Work

The system prompt is sent to the LLM before every user query, establishing:
- **Role/Persona**: Who the agent pretends to be
- **Expertise**: What domain knowledge to apply
- **Response Format**: How to structure outputs
- **Behavioral Guidelines**: Tone, constraints, boundaries

### Connection Flow with System Prompt
```
User Query → Agent → [System Prompt + User Query] → Bedrock/Claude → Specialized Response
```

### Key Code Components

**Creating a Specialized Agent**
```python
system_prompt = """
EXPERTISE:
- Agentic AI architecture and design patterns
- AIOps implementation and monitoring

RESPONSE FORMAT:
1. **Recommendation/Concept**: Technical explanation
2. **Recommendation/Concept**: Technical explanation
3. **Recommendation/Concept**: Technical explanation
"""
ai_expert = Agent(system_prompt=system_prompt)
```

**Comparing Generic vs Specialized**
```python
generic_agent = Agent()                              # No system prompt
specialized_agent = Agent(system_prompt=prompt)      # With system prompt

# Same query, different responses
generic_response = generic_agent("How do I build an AI agent system?")
expert_response = specialized_agent("How do I build an AI agent system?")
```

### Files in This Lab

| File | Purpose |
|------|---------|
| `ai_expert.py` | Specialized Agentic AI & AIOps expert agent with detailed system prompt |
| `compare_agents.py` | Side-by-side comparison of generic vs specialized agent responses |
| `challenge_expert.py` | Fill-in-the-blank exercise to build a "Recipe Chef" agent |
| `challenge_expert_solution.py` | Complete solution for the challenge exercise |

---

## Overview
Learn to create domain-specific agents using system prompts to define expertise, behavior, and response patterns.

## Learning Objectives
- Understand system prompts and their impact
- Create specialized agents for different domains
- Test and iterate on agent behavior
- Compare generic vs specialized responses

## Prerequisites
- Completed Lab 1
- Understanding of basic agent creation

## Step-by-Step Walkthrough

### Step 1: Understanding System Prompts
System prompts define:
- Agent's role and expertise
- Response format and style
- Behavioral guidelines
- Boundaries and limitations

### Step 2: Run Specialized Agent Examples

**1. Agentic AI & AIOps Expert**

**What this demonstrates:** How a system prompt transforms a generic agent into a domain expert with specific expertise, response format, and behavioral guidelines.

**First, open and review the file:** `lab-02-creating-agents/ai_expert.py`

Study the system prompt structure and how it defines the agent's expertise.

**Run from the /labs root directory:**
```bash
python lab-02-creating-agents/ai_expert.py
```

**What you'll see:**
- Agent provides technical recommendations for AI systems
- Exactly 3 specific insights per query (as defined in system prompt)
- Each recommendation includes implementation guidance
- Structured, consistent technical response format

**Try different scenarios:**
- "How do I build a multi-agent system for customer support?"
- "What are the key considerations for AIOps implementation?"
- "How should I design tool integration for agentic AI?"

**2. Compare Generic vs Specialized**

**What this demonstrates:** Side-by-side comparison showing how system prompts dramatically change agent behavior and output quality.

**First, open and review the file:** `lab-02-creating-agents/compare_agents.py`

Study how both agents are created and how the same query produces different results.

**Run from the /labs root directory:**
```bash
python lab-02-creating-agents/compare_agents.py
```

**What you'll see:**
- Same query sent to both generic and specialized agents
- Generic agent jumps straight to code without understanding context or asking clarifying questions
- Specialized agent provides thoughtful considerations, understands the user's actual needs, and gives structured recommendations
- Clear difference in response quality and usefulness

## Key Concepts
- **Role Definition**: Clear expertise area
- **Response Format**: Structured output patterns
- **Behavioral Guidelines**: How to interact
- **Boundary Setting**: What not to do

## Expected Outcomes
- Create agents with distinct personalities
- Understand prompt engineering principles
- See how specialization improves responses
- Build your own domain expert

## Step 4: Learn to Build Specialized Agents

Now build your own specialized agent using the Python interactive shell.

### Part A: Interactive Python Shell Practice

**Start the Python shell:**
```bash
python3
```

**Create a specialized agent with a system prompt:**
```python
# Import Agent
>>> from strands import Agent

# Define a system prompt for a cloud architecture expert
>>> system_prompt = """
... You are a senior cloud architect with 10 years of AWS experience.
... 
... EXPERTISE:
... - Cloud architecture patterns
... - Scalability and performance
... - Security and compliance
... 
... RESPONSE FORMAT:
... - Provide 3 specific recommendations
... - Include technical details
... - Reference AWS services and best practices
... """

# Create specialized agent
>>> cloud_expert = Agent(system_prompt=system_prompt)

# Test it (response streams automatically)
>>> print("Expert: ", end="")
>>> _ = cloud_expert("How should I design a scalable microservices architecture on AWS?")
>>> print()

# Compare with generic agent
>>> generic_agent = Agent()
>>> print("Generic: ", end="")
>>> _ = generic_agent("How should I design a scalable microservices architecture on AWS?")
>>> print()

# Exit
>>> exit()
```

### Part B: Save Your Specialized Agent

```bash
nano lab-02-creating-agents/my_specialist.py
```

**Type this:**
```python
from strands import Agent

system_prompt = """
You are a senior DevOps engineer specializing in CI/CD and automation.

EXPERTISE:
- CI/CD pipeline design
- Infrastructure as Code
- Container orchestration

RESPONSE FORMAT:
- Provide 3 specific recommendations
- Include implementation details
- Reference tools and technologies
"""

devops_expert = Agent(system_prompt=system_prompt)

print("DevOps Expert Agent Ready!")

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    print("Expert: ", end="")
    devops_expert(user_input)  # Response streams automatically
    print()

print("Goodbye!")
```

**Run it:**
```bash
python lab-02-creating-agents/my_specialist.py
```

**What You Just Learned:**
- How to write effective system prompts
- How to define agent expertise and behavior
- How to structure agent responses
- The difference between generic and specialized agents

---

## 🏆 Challenge Exercise

**Objective**: Create a "Recipe Chef" expert agent

**Skills Tested**:
- Writing effective system prompts with persona and guidelines
- Structuring agent responses with specific formats
- Comparing generic vs specialized agent behavior

**Instructions**:
1. Open `lab-02-creating-agents/challenge_expert.py` in your editor
2. Design a system prompt for a culinary expert
3. Replace all `_____` blanks with correct code
4. Save the file
5. Run to compare generic vs expert responses:
   ```bash
   python lab-02-creating-agents/challenge_expert.py
   ```
6. Compare with `ai_expert.py` if stuck

## Next Steps
Proceed to Lab 3 to learn about different model providers.
