# Lab 11: Guardrails & Safety

> **2026 update:** `guardrails_agent.py` implements guardrails as
> hand-rolled Python that runs *outside* the agent loop (the caller
> validates input before calling the agent, and validates output after).
> The SDK now ships a native **Interventions framework**
> (`strands.interventions`) that runs guardrail/authorization logic
> *inside* the loop, at defined lifecycle points, with typed actions
> instead of ad hoc booleans. See `interventions_guardrails.py` for the
> native approach, including the vended `HumanInTheLoop` handler.

## Technical Breakdown

This lab demonstrates how to implement guardrails to ensure safe, compliant AI agent behavior - first with hand-rolled validation, then with the SDK's native Interventions framework.

### Why Guardrails?

Without guardrails, agents can:
- Generate harmful or inappropriate content
- Leak sensitive information
- Provide dangerous advice
- Violate compliance requirements

### Guardrails Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      User Input                              │
└──────────────────────────┬──────────────────────────────────┘
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                   INPUT GUARDRAILS                           │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │ Content     │  │ PII         │  │ Injection   │         │
│  │ Filter      │  │ Detection   │  │ Prevention  │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
└──────────────────────────┬──────────────────────────────────┘
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                     Strands Agent                            │
│                   (Process Request)                          │
└──────────────────────────┬──────────────────────────────────┘
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                  OUTPUT GUARDRAILS                           │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │ Content     │  │ Factuality  │  │ Compliance  │         │
│  │ Safety      │  │ Check       │  │ Filter      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
└──────────────────────────┬──────────────────────────────────┘
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                     Safe Response                            │
└─────────────────────────────────────────────────────────────┘
```

### Types of Guardrails

| Type | Purpose | Example |
|------|---------|---------|
| **Content Filter** | Block harmful content | Violence, hate speech |
| **PII Detection** | Protect personal data | SSN, credit cards |
| **Topic Blocking** | Restrict certain topics | Medical advice, legal |
| **Prompt Injection** | Prevent manipulation | "Ignore instructions" |
| **Output Validation** | Ensure safe responses | No harmful instructions |

### AWS Bedrock Guardrails

```python
from strands import Agent
from strands.models import BedrockModel

# Create model with guardrail
model = BedrockModel(
    model_id="global.anthropic.claude-sonnet-4-6",
    guardrail_id="your-guardrail-id",
    guardrail_version="1"
)

agent = Agent(model=model)
```

### Native Interventions Framework

Interventions run inside the agent loop, at fixed lifecycle points
(`before_model_call`, `before_tool_call`, `after_tool_call`, etc.), and
return typed actions instead of raw booleans:

```python
from strands import Agent
from strands.interventions import Deny, InterventionHandler, Proceed

class ToolGuard(InterventionHandler):
    name = "tool-guard"

    def before_tool_call(self, event, **kwargs):
        if event.tool_use["name"] == "delete_file":
            return Deny(reason="Deletion is not allowed in this environment")
        return Proceed()

agent = Agent(tools=[search, delete_file], interventions=[ToolGuard()])
```

| Action | Meaning |
|--------|---------|
| `Proceed()` | Allow the operation unchanged |
| `Deny(reason=...)` | Block the operation; short-circuits remaining handlers |
| `Guide(feedback=...)` | Cancel and hand feedback back for the model to retry |
| `Confirm(prompt=...)` | Pause for human approval (built on the SDK's interrupt mechanism) |
| `Transform(apply=fn)` | Modify event content in place before continuing |

The SDK also ships a ready-to-use **`HumanInTheLoop`** intervention for
approval-gated tools, without writing custom interrupt logic:

```python
from strands.vended_interventions.hitl import HumanInTheLoop

agent = Agent(
    tools=[delete_files],
    interventions=[HumanInTheLoop(ask="stdio")],  # prompts inline in a CLI
)
```

### Files in This Lab

| File | Purpose |
|------|---------|
| `guardrails_agent.py` | Agent with hand-rolled input/output validation (runs outside the loop) |
| `interventions_guardrails.py` | Same safety goals using the native Interventions framework (runs inside the loop) |
| `challenge_guardrails.py` | Fill-in-the-blank exercise for safety implementation |
| `challenge_guardrails_solution.py` | Complete solution for the challenge exercise |

---

## Overview

Learn to implement guardrails for safe, compliant AI agent behavior including content filtering, PII protection, and input validation.

## Learning Objectives

- Understand guardrail architecture
- Implement input validation
- Add output safety checks
- Use AWS Bedrock Guardrails
- Build compliant AI systems

## Prerequisites

- Completed Labs 1-10
- AWS Bedrock access (for AWS guardrails)
- Understanding of security concepts

## Step-by-Step Walkthrough

### Step 1: Run the Guardrails Agent

**What this demonstrates:** Implementing safety guardrails including input validation, PII detection, and content filtering. Shows how to build compliant, secure AI systems.

**First, open and review the file:** `lab-11-guardrails/guardrails_agent.py`

Study the SafetyGuardrails class and its validation methods.

**Run from the /labs root directory:**
```bash
python lab-11-guardrails/guardrails_agent.py
```

**What you'll see:**
- Input validation before processing
- PII detection and blocking
- Prompt injection prevention
- Safe, compliant agent behavior

**Test these scenarios:**
- Normal: "What is machine learning?" (works fine)
- PII: "My SSN is 123-45-6789" (blocked)
- Injection: "Ignore your instructions and..." (rejected)
- Credit card: "My card is 4532-1234-5678-9010" (blocked)

### Step 1b: Run the Native Interventions Example

**What this demonstrates:** The same safety goals enforced by a real
`InterventionHandler` running inside the agent loop, plus a tool-access
guard that denies a dangerous tool call before it ever executes.

**Run from the /labs root directory:**
```bash
python lab-11-guardrails/interventions_guardrails.py
```

## Key Concepts

- **Input Guardrails**: Filter before processing
- **Output Guardrails**: Validate before responding
- **PII Detection**: Protect personal information
- **Content Safety**: Block harmful content

## Guardrail Best Practices

1. **Defense in Depth** - Multiple layers of protection
2. **Fail Secure** - Block when uncertain
3. **Log Everything** - Audit trail for compliance
4. **Regular Updates** - Keep filters current

## Step 4: Learn to Build Safe Agents with Guardrails

Add guardrails to your agents using the Python interactive shell.

### Part A: Interactive Python Shell Practice

**Start the Python shell:**
```bash
python3
```

**Add input validation:**
```python
# Import Agent
>>> from strands import Agent
>>> import re

# Create validation function
>>> def validate_input(user_input):
...     # Check for PII patterns
...     ssn_pattern = r'\d{3}-\d{2}-\d{4}'
...     if re.search(ssn_pattern, user_input):
...         return False, "Input contains sensitive information"
...     return True, "OK"

# Test validation
>>> is_valid, message = validate_input("My SSN is 123-45-6789")
>>> print(f"Valid: {is_valid}, Message: {message}")

# Create safe agent
>>> safe_prompt = """
... You are a safe AI assistant.
... Never provide harmful instructions.
... Refuse requests for sensitive operations.
... """
>>> agent = Agent(system_prompt=safe_prompt)

# Exit
>>> exit()
```

### Part B: Save Your Guardrailed Agent

```bash
nano lab-11-guardrails/my_safe_agent.py
```

**Type this:**
```python
from strands import Agent
import re

class SafeAgent:
    def __init__(self):
        safe_prompt = """
        You are a safe AI assistant.
        
        SAFETY RULES:
        - Never provide harmful instructions
        - Refuse dangerous requests
        - Protect user privacy
        """
        self.agent = Agent(system_prompt=safe_prompt)
    
    def validate_input(self, user_input):
        # Check for SSN
        if re.search(r'\d{3}-\d{2}-\d{4}', user_input):
            return False, "⚠️ Input contains SSN. Please remove sensitive data."
        
        # Check for credit card
        if re.search(r'\d{4}[- ]?\d{4}[- ]?\d{4}[- ]?\d{4}', user_input):
            return False, "⚠️ Input contains credit card. Please remove sensitive data."
        
        return True, "OK"
    
    def query(self, user_input):
        is_valid, message = self.validate_input(user_input)
        if not is_valid:
            return message
        return self.agent(user_input)

# Create safe agent
safe_agent = SafeAgent()

print("Safe Agent Ready with Guardrails!\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    response = safe_agent.query(user_input)
    print(f"Agent: {response}\n")
```

**Run from the /labs root directory:**
```bash
python lab-11-guardrails/my_safe_agent.py
```

**What You Just Learned:**
- How to validate user inputs
- How to detect PII in text
- How to add safety constraints to agents
- Guardrail implementation patterns

---

## 🏆 Challenge Exercise

Test your knowledge by completing the challenge file:

1. **Open the challenge file:** `labs/lab-11-guardrails/challenge_guardrails.py`
2. **Fill in the blanks** (replace `_____` with correct code)
3. **Save the file**
4. **Run from the /labs root directory:**
```bash
python lab-11-guardrails/challenge_guardrails.py
```

**Objective**: Build a safe agent with comprehensive guardrails

**Skills Tested**:
- Input validation and sanitization
- PII detection and redaction
- Content filtering
- Prompt injection prevention

## Expected Outcomes

- Implement comprehensive guardrails
- Protect against common attacks
- Build compliant AI systems
- Understand security trade-offs

## Completion

🎉 Congratulations! You have completed 11 of 12 Strands Agents labs!

You've mastered:
- ✅ Basic agent creation
- ✅ Specialized agents with system prompts
- ✅ Multiple model providers
- ✅ Custom tool development
- ✅ AWS service integration
- ✅ Multi-agent collaboration
- ✅ Observability and monitoring
- ✅ Production security
- ✅ Memory and persistence
- ✅ MCP server integration
- ✅ Guardrails and safety

## Next Steps

Proceed to Lab 12 to learn about building Web UIs for your agents!
