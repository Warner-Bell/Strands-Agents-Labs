# Lab 3: Model Provider Integration

## Technical Breakdown

This lab shows how to use different AI model providers with the same Strands Agent interface.

### Three Provider Options

**Option 1: AWS Bedrock (Default)**
```python
from strands import Agent
from strands.models import BedrockModel

# Default uses Bedrock with Claude
agent = Agent()

# Or specify a Bedrock model explicitly (current flagship as of the 2026 SDK)
model = BedrockModel(
    model_id="global.anthropic.claude-sonnet-4-6",
    temperature=0.3
)
agent = Agent(model=model)
```

**Option 2: Direct Anthropic API**
```python
# Requires: pip install strands-agents[anthropic]
from strands.models.anthropic import AnthropicModel

model = AnthropicModel(
    client_args={"api_key": os.getenv("ANTHROPIC_API_KEY")},
    max_tokens=1028,
    model_id="claude-sonnet-4-5-20250929",
    params={"temperature": 0.3}
)
agent = Agent(model=model)
```

**Option 3: OpenAI via LiteLLM**
```python
# Requires: pip install strands-agents[litellm]
from strands.models.litellm import LiteLLMModel

model = LiteLLMModel(
    client_args={"api_key": os.getenv("OPENAI_API_KEY")},
    model_id="gpt-4o",
    params={"temperature": 0.3}
)
agent = Agent(model=model)
```

### Connection Flows

**AWS Bedrock**
```
Agent → AWS Bedrock API → Claude/Nova/Llama → Response
        (uses AWS credentials)
```

**Direct Anthropic**
```
Agent → Anthropic API → Claude → Response
        (uses ANTHROPIC_API_KEY)
```

**OpenAI via LiteLLM**
```
Agent → LiteLLM → OpenAI API → GPT → Response
        (uses OPENAI_API_KEY)
```

### Available Bedrock Models
- **Anthropic Claude** - claude-sonnet-4-5, claude-haiku-4-5, claude-opus-4-5 (check the [Bedrock model catalog](https://docs.aws.amazon.com/bedrock/latest/userguide/models-supported.html) for the current lineup — Anthropic ships new Claude versions frequently)
- **Amazon Nova** - nova-micro, nova-lite, nova-pro
- **Meta Llama** - llama3.x models
- **Google Gemini** - gemini-2.5-flash, gemini-2.5-pro (via the native `strands.models.gemini.GeminiModel` provider, not through Bedrock)
- **Mistral, Writer, SageMaker-hosted models** - see [strandsagents.com model providers](https://strandsagents.com/docs/user-guide/concepts/model-providers/) for the full, current list

### Key Code Components

**Configuring Anthropic Model**
```python
from strands.models import AnthropicModel

model = AnthropicModel(
    client_args={"api_key": os.getenv("ANTHROPIC_API_KEY")},
    params={
        "model": "claude-sonnet-4-5-20250929",
        "temperature": 0.3,      # Lower = more focused
        "max_tokens": 4000       # Response length limit
    }
)
agent = Agent(model=model)
```

**Provider Comparison Pattern**
```python
providers = {}
providers["Bedrock"] = Agent()  # Default
providers["Anthropic"] = Agent(model=anthropic_model)
providers["OpenAI"] = Agent(model=openai_model)

# Same query to all providers
for name, agent in providers.items():
    response = agent("Explain ML in 2 sentences")
    print(f"{name}: {response}")
```

### Files in This Lab

| File | Purpose |
|------|---------|
| `anthropic_example.py` | Direct Anthropic API integration with Claude |
| `openai_example.py` | OpenAI GPT integration via LiteLLM |
| `provider_comparison.py` | Compare different Bedrock models (Sonnet vs Haiku vs Nova) |
| `challenge_providers.py` | Fill-in-the-blank exercise for provider configuration |
| `challenge_providers_solution.py` | Complete solution for the challenge exercise |

---

## Overview
Learn to connect Strands agents to different AI model providers including AWS Bedrock, Anthropic, OpenAI, and local Ollama models.

## Learning Objectives
- Understand the model provider abstraction
- Configure agents with different providers
- Compare responses across providers
- Choose optimal providers for different use cases

## Prerequisites
- Completed Labs 1-2
- API keys for different providers (optional)
- Ollama installed (for local models)

## Step-by-Step Walkthrough

### Step 1: Run Provider Examples

**1. Anthropic Direct API**

**What this demonstrates:** Connecting directly to Anthropic's API instead of going through AWS Bedrock. Shows how to configure alternative providers.

**Install the Anthropic package (if not already installed):**
```bash
pip install strands-agents[anthropic]
```

**Add your API key to .env:**
```bash
ANTHROPIC_API_KEY=your_key_here
```

**First, open and review the file:** `lab-03-model-providers/anthropic_example.py`

Study how the AnthropicModel is configured with API keys and parameters.

**Run from the /labs root directory:**
```bash
python lab-03-model-providers/anthropic_example.py
```

**What you'll see:**
- Agent using Claude directly from Anthropic
- Same agent code, different model provider
- Response from Anthropic's API

**2. OpenAI via LiteLLM**

**What this demonstrates:** Using OpenAI's GPT models through the LiteLLM adapter. Shows multi-provider flexibility.

**Install the LiteLLM package (if not already installed):**
```bash
pip install strands-agents[litellm]
```

**Add your API key to .env:**
```bash
OPENAI_API_KEY=your_key_here
```

**First, open and review the file:** `lab-03-model-providers/openai_example.py`

Study how the LiteLLMModel is configured for OpenAI integration.

**Run from the /labs root directory:**
```bash
python lab-03-model-providers/openai_example.py
```

**What you'll see:**
- Agent using GPT-4o from OpenAI
- Different response style compared to Claude
- Same agent interface, different underlying model

### Step 2: Compare Bedrock Models

**What this demonstrates:** Comparing different models available through AWS Bedrock (Claude Sonnet vs Haiku vs Nova). Shows performance and cost trade-offs.

**First, open and review the file:** `lab-03-model-providers/provider_comparison.py`

Study how multiple BedrockModel instances are created with different model IDs.

**Run from the /labs root directory:**
```bash
python lab-03-model-providers/provider_comparison.py
```

**What you'll see:**
- Same query sent to multiple Bedrock models
- Response time differences
- Quality and detail variations
- Cost vs performance trade-offs

## Provider Trade-offs

| Provider | Pros | Cons |
|----------|------|------|
| AWS Bedrock | Enterprise security, multiple models, compliance | Requires AWS account |
| Anthropic Direct | Latest Claude models first, full features | Higher cost |
| OpenAI | Fast responses, versatile | Moderate cost |
| Ollama Local | 100% private, no API costs | Requires local hardware |

## Expected Outcomes
- Configure multiple model providers
- Understand provider trade-offs
- Make informed provider choices
- Switch providers without code changes

## Step 4: Learn to Build with Different Providers

Build agents with different model providers using the Python interactive shell.

### Part A: Interactive Python Shell Practice

**Start the Python shell:**
```bash
python3
```

**Try different providers:**
```python
# Default Bedrock provider
>>> from strands import Agent
>>> bedrock_agent = Agent()
>>> print("Agent: ", end="")
>>> _ = bedrock_agent("Explain quantum computing in one sentence")
>>> print()

# Anthropic Direct (if you have API key)
>>> from strands.models.anthropic import AnthropicModel
>>> import os
>>> anthropic_model = AnthropicModel(
...     client_args={"api_key": os.getenv("ANTHROPIC_API_KEY")},
...     params={"model": "claude-sonnet-4-5-20250929", "temperature": 0.3}
... )
>>> anthropic_agent = Agent(model=anthropic_model)
>>> print("Agent: ", end="")
>>> _ = anthropic_agent("Explain quantum computing in one sentence")
>>> print()

# Exit
>>> exit()
```

### Part B: Save Provider Comparison Script

```bash
nano lab-03-model-providers/my_provider_test.py
```

**Type this:**
```python
from strands import Agent
from strands.models.anthropic import AnthropicModel
import os

# Bedrock agent
bedrock_agent = Agent()

# Anthropic agent (if you have API key)
try:
    anthropic_model = AnthropicModel(
        client_args={"api_key": os.getenv("ANTHROPIC_API_KEY")},
        params={"model": "claude-sonnet-4-5-20250929"}
    )
    anthropic_agent = Agent(model=anthropic_model)
except:
    anthropic_agent = None

query = "Explain machine learning in simple terms"

print("Bedrock Response:")
print(bedrock_agent(query))

if anthropic_agent:
    print("\nAnthropic Response:")
    print(anthropic_agent(query))
```

**Run it:**
```bash
python lab-03-model-providers/my_provider_test.py
```

**What You Just Learned:**
- How to use the default Bedrock provider
- How to configure alternative providers
- How to compare responses across providers
- Provider flexibility without changing agent code

---

## 🏆 Challenge Exercise

**Objective**: Configure multiple model providers and compare them

**Skills Tested**:
- Configuring BedrockModel for AWS Bedrock
- Configuring AnthropicModel for direct Anthropic API
- Understanding model parameters (temperature, max_tokens)
- Comparing responses across different models

**Instructions**:
1. Open `lab-03-model-providers/challenge_providers.py` in your editor
2. Configure both Bedrock and Anthropic models
3. Replace all `_____` blanks with correct code
4. Save the file
5. Run to compare model responses:
   ```bash
   python lab-03-model-providers/challenge_providers.py
   ```
6. Compare with `provider_comparison.py` if stuck

## Next Steps
Proceed to Lab 4 to learn about tool integration.
