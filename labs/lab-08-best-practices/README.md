# Lab 8: Production Best Practices

## Technical Breakdown

This lab covers security, performance, and deployment patterns for production agent systems.

### Security Architecture

The security model has multiple layers:
1. Environment Validation - Check required variables exist
2. Credential Management - Never hardcode secrets
3. Agent Constraints - System prompts with security guidelines
4. Audit Logging - Hash user inputs for privacy

### Secure Agent Manager Pattern

```python
import os
import secrets
import hashlib
from pathlib import Path
from strands import Agent
from dotenv import load_dotenv

class SecureAgentManager:
    def __init__(self):
        self.load_secure_config()
        self.validate_environment()
    
    def load_secure_config(self):
        env_path = Path(".env")
        # Check file permissions (Unix)
        if hasattr(os, 'stat'):
            stat_info = env_path.stat()
            if stat_info.st_mode & 0o077:
                print("Warning: .env has overly permissive permissions")
        load_dotenv(env_path)
    
    def validate_environment(self):
        required = ["AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY"]
        missing = [var for var in required if not os.getenv(var)]
        if missing:
            raise ValueError(f"Missing: {missing}")
    
    def generate_session_id(self):
        return secrets.token_urlsafe(32)
    
    def hash_user_input(self, user_input):
        return hashlib.sha256(user_input.encode()).hexdigest()[:16]
```

### Security-Conscious System Prompt

```python
secure_prompt = """
You are a secure AI assistant with these constraints:

SECURITY GUIDELINES:
- Never expose API keys, passwords, or sensitive data
- Don't execute system commands or file operations
- Refuse requests for sensitive information

RESPONSE POLICY:
- Be helpful within security boundaries
- Explain why certain requests cannot be fulfilled
"""

agent = Agent(system_prompt=secure_prompt)
```

### Automatic Context Management (cost & reliability)

> **Added in the 2026 update.** One of the most common production failure
> modes is the context window filling up over a long conversation: token
> limit errors, rising cost/latency, and information lost in the middle of
> a long history. The SDK now handles this in one line.

```python
from strands import Agent

# Recommended default for most multi-turn agents
agent = Agent(context_manager="auto")
```

`"auto"` composes a `SummarizingConversationManager` (summarizes old
messages before the window fills, at an 0.85 usage threshold) with a
`ContextOffloader` plugin (stores large tool results externally, keeps a
truncated preview, and exposes a `retrieve_offloaded_content` tool).
Strands' own ContextBench benchmarks reported **~55% lower token cost and
higher accuracy** with this default versus no context management.

`"agentic"` hands compression control to the model instead - it sees a
`<context-status>` telemetry block each turn and gets
`summarize_context` / `truncate_context` / `pin_context` tools to manage
its own working memory:

```python
agent = Agent(context_manager="agentic")
```

Notes:
- Your explicit config wins: passing your own `conversation_manager`
  replaces the auto summarizer (the offloader is still added); an existing
  `ContextOffloader` in your plugins list is preserved (no duplicate).
- Setting `context_manager` with a **stateful** model raises `ValueError`
  (stateful models manage context server-side).
- For offloaded content that survives restarts (with session management),
  configure an explicit `ContextOffloader` backed by `FileStorage`/`S3Storage`
  instead of the default in-memory storage.

See `context_management.py` for a runnable example of all three
configurations.

### Files in This Lab

| File | Purpose |
|------|---------|
| `security_best_practices.py` | SecureAgentManager with validation and hashing |
| `context_management.py` | `context_manager="auto"`/`"agentic"` for cost & reliability |
| `challenge_best_practices.py` | Fill-in-the-blank exercise for production security |
| `challenge_best_practices_solution.py` | Complete solution for the challenge exercise |

---

## Overview
Learn production deployment patterns, security best practices, and maintenance strategies.

## Learning Objectives
- Implement security and configuration best practices
- Optimize agent performance and cost
- Deploy agents to production environments

## Prerequisites
- Completed Labs 1-7
- Understanding of production systems

## Step-by-Step Walkthrough

### Step 1: Run Security Implementation Example

**What this demonstrates:** Production-ready security patterns including environment validation, input hashing, secure configuration, and error handling.

**First, open and review the file:** `lab-08-best-practices/security_best_practices.py`

Study the SecureAgentManager class and its validation methods.

**Run from the /labs root directory:**
```bash
python lab-08-best-practices/security_best_practices.py
```

**What you'll see:**
- Environment variable validation on startup
- Secure session ID generation
- User input hashing for privacy-safe logging
- Security-constrained agent behavior
- Proper error handling without information leakage

**Try these to test security:**
- Normal queries work fine
- Agent refuses dangerous requests
- Credentials never exposed in logs
- Errors handled gracefully

## Production Recommendations

### Credential Management
```bash
# Use .env file with restricted permissions
chmod 600 .env

# Or use AWS Secrets Manager
aws secretsmanager get-secret-value --secret-id my-agent-secrets
```

### IAM Best Practices
Only grant permissions the agent actually needs (least privilege).

## Expected Outcomes
- Deploy production-ready agents
- Implement comprehensive security
- Monitor and maintain systems effectively

## Step 4: Learn to Build Secure Agents

Add security features to your agents using the Python interactive shell.

### Part A: Interactive Python Shell Practice

**Start the Python shell:**
```bash
python3
```

**Add input validation:**
```python
# Import Agent
>>> from strands import Agent
>>> import os

# Validate environment
>>> required_vars = ["AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY"]
>>> missing = [var for var in required_vars if not os.getenv(var)]
>>> if missing:
...     print(f"Missing: {missing}")
... else:
...     print("Environment validated")

# Create secure agent
>>> secure_prompt = """
... You are a secure assistant.
... Never expose credentials or sensitive data.
... Refuse requests for system commands.
... """
>>> agent = Agent(system_prompt=secure_prompt)

# Exit
>>> exit()
```

### Part B: Save Your Secure Agent

```bash
nano lab-08-best-practices/my_secure_agent.py
```

**Type this:**
```python
from strands import Agent
from dotenv import load_dotenv
import os
import hashlib

class SecureAgent:
    def __init__(self):
        load_dotenv()
        self.validate_environment()
        
        secure_prompt = """
        You are a secure AI assistant.
        
        SECURITY RULES:
        - Never expose API keys or credentials
        - Don't execute system commands
        - Refuse requests for sensitive information
        """
        
        self.agent = Agent(system_prompt=secure_prompt)
    
    def validate_environment(self):
        required = ["AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY"]
        missing = [var for var in required if not os.getenv(var)]
        if missing:
            raise ValueError(f"Missing environment variables: {missing}")
        print("✅ Environment validated")
    
    def hash_input(self, user_input):
        return hashlib.sha256(user_input.encode()).hexdigest()[:16]
    
    def query(self, user_input):
        input_hash = self.hash_input(user_input)
        print(f"[Security] Input hash: {input_hash}")
        return self.agent(user_input)

# Create secure agent
secure_agent = SecureAgent()

print("\nSecure Agent Ready!\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    response = secure_agent.query(user_input)
    print(f"Agent: {response}\n")
```

**Run it:**
```bash
python lab-08-best-practices/my_secure_agent.py
```

**What You Just Learned:**
- How to validate environment configuration
- How to add security constraints to agents
- How to hash user inputs for logging
- Production security patterns

---

## 🏆 Challenge Exercise

**Objective**: Build a production-ready agent with security features

**Skills Tested**:
- Input validation and sanitization
- Error handling and retry logic
- Rate limiting and resource management
- Security configuration management

**Instructions**:
1. Open `lab-08-best-practices/challenge_best_practices.py` in your editor
2. Implement InputValidator, RateLimiter, and retry logic
3. Replace all `_____` blanks with correct code
4. Save the file
5. Run to test security features:
   ```bash
   python lab-08-best-practices/challenge_best_practices.py
   ```
6. Compare with `security_best_practices.py` if stuck

## Completion
🎉 Congratulations! You've completed Lab 8 of 12.

**Skills Mastered:**
- ✅ Input validation and sanitization
- ✅ Error handling with retry logic
- ✅ Rate limiting for resource management
- ✅ Secure configuration management
- ✅ Production-ready agent patterns

**Next:** Continue to [Lab 9: Memory & Persistence](../lab-09-memory-persistence/README.md) to learn about agent memory and conversation history.
