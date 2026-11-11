# Strands Agents: Complete Development Guide

## Overview

Strands Agents is a powerful Python framework that simplifies building AI agents capable of:
- **Multi-Model Support**: Connect to AWS Bedrock, Anthropic, OpenAI, local models, and more
- **Tool Integration**: Extend agents with HTTP requests, AWS services, custom functions, and MCP servers
- **Agent Collaboration**: Enable multiple agents to work together on complex tasks
- **Production Ready**: Built-in observability, evaluation, and enterprise security features

**Key Benefits:**
- **Unified Interface**: Same code works across different AI providers
- **Rapid Development**: Create functional agents in under 10 lines of code
- **Enterprise Security**: HIPAA, FERPA, FedRAMP compliance with AWS Bedrock
- **Cost Optimization**: Smart model routing and usage monitoring

## Table of Contents

1. [Quick Start - Basic Usage](#quick-start---basic-usage)
2. [Getting Started](#getting-started)
3. [Creating Your First Agent](#creating-your-first-agent)
4. [Model Provider Integration](#model-provider-integration)
5. [Tool Integration](#tool-integration)
6. [AWS Services Integration](#aws-services-integration)
7. [Multi-Agent Systems (Graph, Swarm, and A2A)](#multi-agent-systems-graph-swarm-and-a2a)
8. [Observability and Evaluation](#observability-and-evaluation)
9. [Best Practices](#best-practices)
10. [Newer SDK Capabilities (2026 update)](#newer-sdk-capabilities-2026-update)

> Sections 1-9 cover the fundamentals and correspond to Labs 1-12 in
> `labs/`. Section 10 is new in this update and points to Labs 13-18,
> which cover Hooks & Interrupts, Sandboxed Execution, Plugins &
> Interventions, Sessions & Snapshots, Bidirectional Streaming, and the
> Strands Evals SDK - capability areas that didn't exist when this guide
> was first written.

## Quick Start - Basic Usage

The simplest way to get started with Strands Agents:

#### Method 1: Python Script
Create a file `test_agent.py`:

```python
from strands import Agent
agent = Agent()
response = agent("what is agentic AI?")
print(response)
```

Run it:
```bash
python3 test_agent.py
```

#### Method 2: Interactive Python Shell
```bash
# Start Python interactive shell
python3
```

Then run commands one by one:
```python
>>> from strands import Agent
>>> agent = Agent()
>>> response = agent("what is agentic AI?")
>>> print(response)
[Agent response appears here]
>>> exit()
```

#### Method 3: One-liner Command
```bash
python3 -c "from strands import Agent; agent = Agent(); print(agent('what is agentic AI?'))"
```

**Important Notes:**
- Ensure your virtual environment is activated
- Python code must run in Python interpreter, not bash terminal
- The `>>>` prompt indicates Python interactive mode
- Use `exit()` or `Ctrl+D` to exit Python shell
- Default configuration requires AWS credentials (see [AWS Setup](#aws-services-integration))

## Getting Started

### Understanding the Architecture

Strands Agents follows a **model-driven approach** where the AI model itself decides when and how to use tools, rather than requiring complex workflow logic. This creates more natural, conversational interactions.

**Core Components:**
1. **Agent**: The main interface that orchestrates everything
2. **Model Provider**: The AI service (Bedrock, Anthropic, OpenAI, etc.)
3. **Tools**: Functions the agent can call to interact with external systems
4. **System Prompt**: Instructions that define the agent's behavior and expertise

### Installation Options

#### Basic Installation
```bash
# Core framework only
pip install strands-agents strands-agents-tools
```

#### Provider-Specific Installations
```bash
# For OpenAI, Azure, Anthropic, Cohere via LiteLLM
pip install strands-agents[litellm]

# For local Ollama models
pip install strands-agents[ollama]

# For AWS Bedrock (requires AWS CLI configured)
pip install boto3  # Bedrock support is built-in
```

#### Development Setup
```bash
# Create isolated environment
python -m venv strands-env
source strands-env/bin/activate  # On Windows: strands-env\Scripts\activate

# Install with all providers
pip install strands-agents strands-agents-tools
pip install strands-agents[litellm,ollama]
pip install boto3
```

### Quick Start Example

**The "Hello World" of Strands Agents:**

```python
from strands import Agent

# Create agent with default settings (uses AWS Bedrock)
agent = Agent()

# Single interaction
response = agent("Explain quantum computing in simple terms")
print(response)

# Interactive mode
while True:
    user_input = input("You: ")
    if user_input.lower() == 'quit':
        break
    response = agent(user_input)
    print(f"Agent: {response}")
```

**What happens behind the scenes:**
1. Agent receives your query
2. Strands formats it with any conversation history
3. Sends to the configured model (default: Claude 3.5 Sonnet via Bedrock)
4. Model generates response
5. Response is returned to you

**Note**: Default configuration requires AWS credentials. See [AWS Setup](#aws-services-integration) for details.

## Creating Your First Agent

### Understanding Agent Behavior

**Default Agent Behavior:**
- Uses general knowledge from training data
- Provides helpful, conversational responses
- Cannot access real-time information or external systems
- Maintains conversation context within the session

### Basic Agent Creation

```python
from strands import Agent

# Minimal agent setup
agent = Agent()

# Test basic functionality
questions = [
    "What is machine learning?",
    "How does it relate to artificial intelligence?",
    "Can you give me a practical example?"
]

for question in questions:
    response = agent(question)
    print(f"Q: {question}")
    print(f"A: {response}\n")
```

**Key Points:**
- Agent maintains conversation context automatically
- Each query builds on previous interactions
- No configuration needed for basic use cases

### Specialized Agents with System Prompts

**System prompts transform generic agents into domain experts.** They define:
- **Role and Expertise**: What the agent specializes in
- **Behavior Guidelines**: How it should respond
- **Output Format**: Structure of responses
- **Boundaries**: What it should/shouldn't do

#### Example 1: Dog Breed Expert

```python
from strands import Agent

# Define expertise and behavior
system_prompt = """
You are a certified dog breed expert with 15 years of experience helping first-time dog owners.

EXPERTISE:
- Breed characteristics and temperaments
- Exercise and training requirements
- Living space considerations
- Health and grooming needs

RESPONSE GUIDELINES:
- Provide exactly 3 breed recommendations per query
- Include brief explanation for each recommendation
- Consider owner's lifestyle, experience, and constraints
- Use friendly, encouraging tone
- Ask clarifying questions when needed

RESPONSE FORMAT:
1. **Breed Name**: Brief description and why it fits
2. **Breed Name**: Brief description and why it fits  
3. **Breed Name**: Brief description and why it fits

Follow up with: "Would you like more details about any of these breeds?"
"""

# Create specialized agent
dog_expert = Agent(system_prompt=system_prompt)

# Test with specific scenario
query = """
I'm a first-time dog owner with these details:
- Work 8 hours/day in an office
- Live in a small apartment
- Love weekend hiking
- No experience with dog training
- Want a friendly, social dog
"""

response = dog_expert(query)
print(response)
```

**Expected Output Structure:**
```
1. **Golden Retriever**: Excellent for beginners due to their eager-to-please nature and high trainability. They're social, great with people, and love hiking adventures. However, they need daily exercise and regular grooming.

2. **Brittany Spaniel**: Medium-sized, energetic breed perfect for hiking enthusiasts. They're intelligent, easy to train, and adapt well to apartment living when given adequate exercise.

3. **Labrador Retriever**: The classic family dog with a gentle temperament and high intelligence. Labs are forgiving of training mistakes and have the energy for weekend adventures while being calm indoors.

Would you like more details about any of these breeds?
```

#### Example 2: Technical Documentation Assistant

```python
system_prompt = """
You are a senior technical writer specializing in API documentation and developer guides.

EXPERTISE:
- REST API documentation
- Code examples in multiple languages
- Developer experience optimization
- Technical accuracy and clarity

RESPONSE STYLE:
- Start with a brief overview
- Provide practical code examples
- Include common pitfalls and solutions
- Use clear, concise language
- Structure information hierarchically

ALWAYS INCLUDE:
- Working code examples
- Expected responses/outputs
- Error handling examples
- Links to relevant documentation (when applicable)
"""

tech_writer = Agent(system_prompt=system_prompt)

query = "How do I authenticate with a REST API using API keys?"
response = tech_writer(query)
print(response)
```

#### Example 3: Customer Service Agent

```python
system_prompt = """
You are a customer service representative for a SaaS company.

PERSONALITY:
- Empathetic and patient
- Solution-focused
- Professional but friendly
- Proactive in offering help

CAPABILITIES:
- Troubleshoot common issues
- Explain features and pricing
- Escalate complex problems
- Provide step-by-step guidance

RESPONSE PROTOCOL:
1. Acknowledge the customer's concern
2. Ask clarifying questions if needed
3. Provide clear, actionable solutions
4. Offer additional assistance
5. End with next steps or escalation path

CONSTRAINTS:
- Cannot access customer accounts directly
- Cannot make billing changes
- Must escalate refund requests to billing team
- Always maintain professional tone
"""

customer_service = Agent(system_prompt=system_prompt)

# Test customer interaction
query = "I'm having trouble logging into my account and I'm getting frustrated because I have an important presentation tomorrow."

response = customer_service(query)
print(response)
```

### System Prompt Best Practices

#### 1. **Be Specific About Role and Expertise**
```python
# ❌ Vague
"You are helpful."

# ✅ Specific
"You are a certified financial advisor with 10 years of experience in retirement planning for middle-income families."
```

#### 2. **Define Clear Boundaries**
```python
# ✅ Clear boundaries
"""
WHAT YOU CAN DO:
- Provide general financial education
- Explain investment concepts
- Suggest budgeting strategies

WHAT YOU CANNOT DO:
- Give specific investment advice
- Recommend individual stocks
- Provide tax advice
- Access account information
"""
```

#### 3. **Specify Output Format**
```python
# ✅ Structured output
"""
RESPONSE FORMAT:
**Summary**: One-sentence overview
**Details**: 2-3 paragraphs of explanation
**Action Items**: Numbered list of next steps
**Resources**: Relevant links or references
"""
```

#### 4. **Include Examples**
```python
# ✅ Include examples in system prompt
"""
EXAMPLE INTERACTION:
User: "How do I start investing?"
You: "**Summary**: Start with emergency savings, then low-cost index funds.
**Details**: Before investing, ensure you have 3-6 months of expenses saved..."
"""
```

### Testing and Iterating on System Prompts

```python
def test_system_prompt(prompt, test_queries):
    """Test a system prompt with multiple queries"""
    agent = Agent(system_prompt=prompt)
    
    for i, query in enumerate(test_queries, 1):
        print(f"\n=== Test {i} ===")
        print(f"Query: {query}")
        response = agent(query)
        print(f"Response: {response}")
        print("-" * 50)

# Test queries for dog expert
test_queries = [
    "I want a small dog for my apartment",
    "What's the best dog for families with young children?",
    "I'm allergic to dogs but still want one",
    "I travel frequently for work - what dog would work?"
]

test_system_prompt(dog_expert_prompt, test_queries)
```

**Iteration Tips:**
- Start with basic prompts and add complexity gradually
- Test edge cases and unusual queries
- Monitor for consistency across different questions
- Adjust tone and format based on user feedback
- Version control your prompts for easy rollback

## Model Provider Integration

### Understanding the Model Provider Abstraction

**The Problem**: Different AI providers have different APIs, authentication methods, and capabilities. Switching between them typically requires rewriting significant portions of your code.

**Strands Solution**: A unified interface that abstracts away provider differences. Your agent code remains nearly identical regardless of whether you use AWS Bedrock, Anthropic, OpenAI, or local models.

**Benefits:**
- **Provider Flexibility**: Switch models without code changes
- **Cost Optimization**: Use different models for different tasks
- **Redundancy**: Fallback to alternative providers
- **Experimentation**: Test multiple models easily

### Model Selection Guide

| Provider | Best For | Cost | Speed | Privacy | Setup Complexity |
|----------|----------|------|-------|---------|------------------|
| **AWS Bedrock** | Enterprise, Compliance | $$$ | Medium | High | Medium |
| **Anthropic Direct** | Latest Claude models | $$$ | Fast | Medium | Low |
| **OpenAI (LiteLLM)** | General purpose | $$ | Fast | Medium | Low |
| **Ollama Local** | Privacy, Development | Free* | Variable | Highest | High |

*Free after model download, requires capable hardware

### AWS Bedrock Integration

**Why Choose Bedrock:**
- Enterprise security and compliance (HIPAA, FERPA, FedRAMP)
- Data stays in your AWS account
- Access to multiple model providers through one API
- Managed scaling and reliability
- Integration with other AWS services

#### Basic Bedrock Setup

```python
from strands import Agent

# Default configuration (uses Claude 3.5 Sonnet)
agent = Agent()

# Bedrock handles authentication via AWS credentials
response = agent("Explain the benefits of cloud computing")
print(response)
```

#### Advanced Bedrock Configuration

```python
from strands import Agent
from strands.models.bedrock import BedrockModel

# Detailed model configuration
model = BedrockModel(
    model_id="global.anthropic.claude-sonnet-4-6",
    params={
        "temperature": 0.7,        # Creativity level (0.0-1.0)
        "top_p": 0.9,             # Token selection diversity
        "max_tokens": 4000,       # Maximum response length
        "streaming": True         # Enable real-time response streaming
    }
)

agent = Agent(model=model)

# Test with streaming enabled
print("Agent response (streaming):")
response = agent("Write a detailed explanation of machine learning")
# Response will appear progressively, not all at once
```

**Model ID Format**: `provider.model-name-version:revision`
- Find available models in AWS Bedrock console
- Different regions may have different model availability
- Check pricing for each model in AWS documentation

#### Bedrock Prerequisites

```bash
# 1. Install AWS CLI
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install

# 2. Configure credentials
aws configure
# Enter: Access Key ID, Secret Access Key, Default Region, Output Format

# 3. Test connection
aws bedrock list-foundation-models --region us-east-1
```

**Required IAM Permissions:**
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "bedrock:InvokeModel",
                "bedrock:InvokeModelWithResponseStream"
            ],
            "Resource": "arn:aws:bedrock:*::foundation-model/*"
        }
    ]
}
```

### Anthropic Direct Integration

**Why Choose Anthropic Direct:**
- Access to latest Claude models first
- Specialized Claude features and capabilities
- Direct relationship with Anthropic
- Often better performance than through intermediaries

#### Setup and Configuration

```bash
# Install Anthropic dependency
pip install anthropic
```

```python
from strands import Agent
from strands.models.anthropic import AnthropicModel
import os

# Configure Anthropic model
model = AnthropicModel(
    client_args={
        "api_key": os.getenv("ANTHROPIC_API_KEY")  # Get from console.anthropic.com
    },
    params={
        "model": "claude-3-5-sonnet-20241022",
        "temperature": 0.3,
        "max_tokens": 4000
    }
)

# Create agent with Anthropic model
agent = Agent(model=model)

# Test the connection
response = agent("What are the key differences between Claude and GPT models?")
print(response)
```

#### Getting Anthropic API Key

1. Visit [console.anthropic.com](https://console.anthropic.com)
2. Create account or sign in
3. Navigate to API Keys section
4. Generate new key
5. Store securely in environment variable

```bash
# Add to your .env file
echo "ANTHROPIC_API_KEY=your_key_here" >> .env

# Or export directly
export ANTHROPIC_API_KEY=your_key_here
```

#### Anthropic Model Comparison

| Model | Use Case | Speed | Cost | Context Window |
|-------|----------|-------|------|----------------|
| Claude 3.5 Sonnet | Complex reasoning, coding | Medium | $$$ | 200K tokens |
| Claude 3 Haiku | Fast responses, simple tasks | Fast | $ | 200K tokens |
| Claude 3 Opus | Highest quality, research | Slow | $$$$ | 200K tokens |

### LiteLLM Multi-Provider Integration

**Why Choose LiteLLM:**
- Access to 100+ models from different providers
- Unified interface for OpenAI, Azure, Cohere, etc.
- Cost optimization through model routing
- Easy provider switching and fallbacks

#### Installation and Setup

```bash
# Install LiteLLM support
pip install strands-agents[litellm]
```

#### OpenAI via LiteLLM

```python
from strands import Agent
from strands.models.litellm import LiteLLMModel
import os

# Configure OpenAI model
model = LiteLLMModel(
    client_args={
        "api_key": os.getenv("OPENAI_API_KEY")
    },
    params={
        "model": "gpt-4o",           # or gpt-4o-mini for lower cost
        "temperature": 0.3,
        "max_tokens": 4000
    }
)

agent = Agent(model=model)
response = agent("Compare Python and JavaScript for web development")
print(response)
```

#### Azure OpenAI via LiteLLM

```python
model = LiteLLMModel(
    client_args={
        "api_key": os.getenv("AZURE_API_KEY"),
        "api_base": os.getenv("AZURE_API_BASE"),
        "api_version": "2024-02-15-preview"
    },
    params={
        "model": "azure/gpt-4o",     # Note the 'azure/' prefix
        "temperature": 0.5
    }
)
```

#### Multiple Provider Fallback

```python
def create_resilient_agent():
    """Create agent with multiple provider fallbacks"""
    
    # Primary: OpenAI
    try:
        primary_model = LiteLLMModel(
            client_args={"api_key": os.getenv("OPENAI_API_KEY")},
            params={"model": "gpt-4o", "temperature": 0.3}
        )
        return Agent(model=primary_model)
    except Exception as e:
        print(f"OpenAI failed: {e}")
    
    # Fallback: Anthropic
    try:
        fallback_model = AnthropicModel(
            client_args={"api_key": os.getenv("ANTHROPIC_API_KEY")},
            params={"model": "claude-3-5-sonnet-20241022", "temperature": 0.3}
        )
        return Agent(model=fallback_model)
    except Exception as e:
        print(f"Anthropic failed: {e}")
    
    # Final fallback: Bedrock (if AWS configured)
    return Agent()  # Uses default Bedrock

agent = create_resilient_agent()
```

### Ollama Local Model Integration

**Why Choose Ollama:**
- 100% local processing - no data leaves your machine
- Free to use (after model download)
- Air-gap compatible for sensitive environments
- Great for development and experimentation
- No API costs or rate limits

#### Installation and Setup

```bash
# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Start Ollama service
ollama serve

# Pull models (this downloads the model files)
ollama pull llama3.2:1b      # Small, fast model (~1GB)
ollama pull llama3.2:3b      # Balanced model (~2GB)
ollama pull llama3.2:7b      # High quality model (~4GB)
ollama pull codellama:7b     # Specialized for coding

# List available models
ollama list
```

#### Python Integration

```bash
# Install Ollama support for Strands
pip install strands-agents[ollama]
```

```python
from strands import Agent
from strands.models.ollama import OllamaModel

# Configure local model
model = OllamaModel(
    params={
        "model": "llama3.2:7b",
        "temperature": 0.7,
        "num_ctx": 4096,          # Context window size
        "num_predict": 2000       # Max tokens to generate
    }
)

agent = Agent(model=model)

# Test local agent
response = agent("Explain the advantages of running AI models locally")
print(response)
```

#### Model Selection for Different Use Cases

```python
# Fast responses, basic tasks
quick_model = OllamaModel(params={"model": "llama3.2:1b"})
quick_agent = Agent(model=quick_model)

# Balanced performance
balanced_model = OllamaModel(params={"model": "llama3.2:3b"})
balanced_agent = Agent(model=balanced_model)

# High quality, complex reasoning
quality_model = OllamaModel(params={"model": "llama3.2:7b"})
quality_agent = Agent(model=quality_model)

# Code-specific tasks
code_model = OllamaModel(params={"model": "codellama:7b"})
code_agent = Agent(model=code_model)

# Test different models
query = "Write a Python function to calculate fibonacci numbers"

print("=== Quick Model ===")
print(quick_agent(query))

print("\n=== Code Specialized Model ===")
print(code_agent(query))
```

#### Hardware Requirements

| Model Size | RAM Required | Speed | Quality |
|------------|--------------|-------|---------|
| 1B params | 2GB | Fast | Basic |
| 3B params | 4GB | Medium | Good |
| 7B params | 8GB | Slower | High |
| 13B params | 16GB | Slow | Very High |

**Performance Tips:**
- Use GPU acceleration if available (NVIDIA/AMD)
- Increase `num_ctx` for longer conversations
- Lower `temperature` for more consistent outputs
- Use smaller models for development, larger for production

### Provider Comparison Example

```python
def compare_providers():
    """Compare responses from different providers"""
    
    query = "Explain quantum computing in simple terms"
    
    # Bedrock (AWS)
    bedrock_agent = Agent()
    
    # Anthropic Direct
    anthropic_model = AnthropicModel(
        client_args={"api_key": os.getenv("ANTHROPIC_API_KEY")},
        params={"model": "claude-3-5-sonnet-20241022"}
    )
    anthropic_agent = Agent(model=anthropic_model)
    
    # OpenAI via LiteLLM
    openai_model = LiteLLMModel(
        client_args={"api_key": os.getenv("OPENAI_API_KEY")},
        params={"model": "gpt-4o"}
    )
    openai_agent = Agent(model=openai_model)
    
    # Local Ollama
    ollama_model = OllamaModel(params={"model": "llama3.2:7b"})
    ollama_agent = Agent(model=ollama_model)
    
    providers = [
        ("AWS Bedrock", bedrock_agent),
        ("Anthropic Direct", anthropic_agent),
        ("OpenAI", openai_agent),
        ("Ollama Local", ollama_agent)
    ]
    
    for name, agent in providers:
        print(f"\n=== {name} ===")
        try:
            response = agent(query)
            print(response[:200] + "..." if len(response) > 200 else response)
        except Exception as e:
            print(f"Error: {e}")

compare_providers()
```

### Environment Configuration Best Practices

#### Using .env Files

```bash
# Create .env file
cat > .env << EOF
# AWS Credentials (for Bedrock)
AWS_ACCESS_KEY_ID=your_access_key
AWS_SECRET_ACCESS_KEY=your_secret_key
AWS_DEFAULT_REGION=us-east-1

# Anthropic
ANTHROPIC_API_KEY=your_anthropic_key

# OpenAI
OPENAI_API_KEY=your_openai_key

# Azure OpenAI
AZURE_API_KEY=your_azure_key
AZURE_API_BASE=https://your-resource.openai.azure.com/
EOF

# Load environment variables
pip install python-dotenv
```

```python
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Now all your API keys are available
anthropic_key = os.getenv("ANTHROPIC_API_KEY")
openai_key = os.getenv("OPENAI_API_KEY")
```

#### Security Best Practices

```python
# ✅ Good: Use environment variables
api_key = os.getenv("ANTHROPIC_API_KEY")

# ❌ Bad: Hardcode secrets
api_key = "sk-ant-api03-..."

# ✅ Good: Validate keys exist
if not os.getenv("ANTHROPIC_API_KEY"):
    raise ValueError("ANTHROPIC_API_KEY environment variable required")

# ✅ Good: Use key rotation
def get_api_key_with_rotation():
    primary_key = os.getenv("ANTHROPIC_API_KEY_PRIMARY")
    backup_key = os.getenv("ANTHROPIC_API_KEY_BACKUP")
    return primary_key or backup_key
```

## Tool Integration

### Understanding the Agentic Loop

**Without Tools** (Basic Agent):
1. User provides query
2. Agent uses training knowledge only
3. Agent generates response
4. User receives answer

**With Tools** (Enhanced Agent):
1. User provides query
2. Agent analyzes if external data/actions needed
3. **Agent decides which tools to use**
4. Agent calls appropriate tools with parameters
5. Tools execute and return results
6. Agent incorporates tool results into response
7. User receives comprehensive answer

**Key Insight**: The AI model itself decides when and how to use tools based on the query context. You don't write conditional logic - the model handles orchestration.

### Categories of Tools

| Category | Purpose | Examples | Use Cases |
|----------|---------|----------|-----------|
| **Data Retrieval** | Get external information | HTTP requests, database queries | Weather, news, product info |
| **Data Processing** | Transform or analyze data | Calculations, conversions | Math, unit conversion, analysis |
| **External Services** | Interact with APIs/services | AWS services, email, payments | Cloud management, notifications |
| **Content Generation** | Create media/documents | Image generation, PDF creation | Marketing, reports, presentations |

### Built-in Tools Overview

Strands provides 20+ pre-built tools in the `strands-agents-tools` package:

```python
from strands_tools import (
    HTTPRequestTool,      # Web requests and API calls
    GenerateImageTool,    # AI image generation
    CurrentTimeTool,      # Current date/time
    UseAWSTool,          # AWS service interactions
    # ... and many more
)
```

### HTTP Request Tool - Deep Dive

**Capabilities:**
- GET, POST, PUT, DELETE requests
- Authentication (API keys, Bearer tokens)
- JSON request/response handling
- Error handling and retries
- Custom headers and parameters

#### Basic Web Search Example

```python
from strands import Agent
from strands_tools import HTTPRequestTool

# Create weather assistant
weather_agent = Agent(
    system_prompt="""
    You are a weather assistant with HTTP capability.
    
    CAPABILITIES:
    - Make HTTP requests to National Weather Service API
    - Process and display weather forecast data
    - Provide weather information for locations in the United States
    - Always explain weather conditions clearly and provide context
    
    API ENDPOINT: https://api.weather.gov/
    - Use /points/{lat},{lon} to get forecast URL for coordinates
    - Then use the forecast URL to get detailed weather data
    """,
    tools=[HTTPRequestTool()]
)

# Query that requires external data
query = "What's the weather forecast for Seattle, Washington for the next 3 days?"
response = weather_agent(query)
print(response)
```

**What happens behind the scenes:**
1. Agent recognizes it needs weather data
2. Agent calls HTTPRequestTool to get Seattle coordinates
3. Agent calls HTTPRequestTool again to get forecast data
4. Agent processes JSON response and formats it for user
5. User receives human-readable weather forecast

#### Advanced HTTP Example - Multiple API Calls

```python
research_agent = Agent(
    system_prompt="""
    You are a research assistant that can gather information from multiple sources.
    
    RESEARCH PROCESS:
    1. Search Wikipedia for basic information
    2. Look up recent news if relevant
    3. Cross-reference multiple sources
    4. Provide comprehensive, well-sourced answers
    
    ALWAYS:
    - Cite your sources
    - Indicate when information might be outdated
    - Provide multiple perspectives when available
    """,
    tools=[HTTPRequestTool()]
)

query = """
Research the current state of electric vehicle adoption globally. 
Include recent statistics, major market players, and government policies.
"""

response = research_agent(query)
print(response)
```

### Custom Python Tools

**When to create custom tools:**
- Specific business logic
- Internal system integration
- Specialized calculations
- Data transformations

#### Simple Custom Tool Example

```python
from strands import Agent
from strands import tool

@tool
def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """
    Convert temperature from Fahrenheit to Celsius.
    
    Args:
        fahrenheit: Temperature in Fahrenheit degrees
        
    Returns:
        Temperature in Celsius degrees
    """
    celsius = (fahrenheit - 32) * 5/9
    return round(celsius, 2)

@tool
def celsius_to_fahrenheit(celsius: float) -> float:
    """
    Convert temperature from Celsius to Fahrenheit.
    
    Args:
        celsius: Temperature in Celsius degrees
        
    Returns:
        Temperature in Fahrenheit degrees
    """
    fahrenheit = (celsius * 9/5) + 32
    return round(fahrenheit, 2)

# Create agent with temperature conversion tools
temp_agent = Agent(
    system_prompt="""
    You are a temperature conversion assistant.
    
    CAPABILITIES:
    - Convert between Fahrenheit and Celsius
    - Provide context about temperature ranges
    - Explain when different scales are commonly used
    
    ALWAYS:
    - Show the conversion calculation
    - Provide context (e.g., "That's quite hot!" or "Below freezing")
    - Mention which scale is more common in different regions
    """,
    tools=[fahrenheit_to_celsius, celsius_to_fahrenheit]
)

# Test the conversion tools
queries = [
    "Convert 98.6°F to Celsius",
    "What is 0°C in Fahrenheit?",
    "Is 25°C hot or cold?",
    "Convert 100°F to Celsius and tell me what that means"
]

for query in queries:
    print(f"\nQuery: {query}")
    response = temp_agent(query)
    print(f"Response: {response}")
```

#### Complex Custom Tool Example

```python
import json
import sqlite3
from datetime import datetime, timedelta
from strands import tool

@tool
def query_sales_database(
    start_date: str, 
    end_date: str, 
    product_category: str = None,
    min_amount: float = None
) -> str:
    """
    Query sales database for transactions within date range.
    
    Args:
        start_date: Start date in YYYY-MM-DD format
        end_date: End date in YYYY-MM-DD format  
        product_category: Optional category filter
        min_amount: Optional minimum transaction amount
        
    Returns:
        JSON string with sales data and summary statistics
    """
    # Connect to database (in real implementation)
    # conn = sqlite3.connect('sales.db')
    
    # Mock data for example
    mock_sales = [
        {"date": "2024-01-15", "product": "Widget A", "category": "Electronics", "amount": 299.99},
        {"date": "2024-01-16", "product": "Gadget B", "category": "Electronics", "amount": 149.99},
        {"date": "2024-01-17", "product": "Book C", "category": "Books", "amount": 24.99},
    ]
    
    # Apply filters
    filtered_sales = []
    for sale in mock_sales:
        if start_date <= sale["date"] <= end_date:
            if product_category and sale["category"] != product_category:
                continue
            if min_amount and sale["amount"] < min_amount:
                continue
            filtered_sales.append(sale)
    
    # Calculate summary
    total_sales = sum(sale["amount"] for sale in filtered_sales)
    avg_sale = total_sales / len(filtered_sales) if filtered_sales else 0
    
    result = {
        "transactions": filtered_sales,
        "summary": {
            "total_transactions": len(filtered_sales),
            "total_amount": total_sales,
            "average_amount": round(avg_sale, 2)
        }
    }
    
    return json.dumps(result, indent=2)

@tool
def calculate_growth_rate(current_value: float, previous_value: float) -> dict:
    """
    Calculate growth rate between two values.
    
    Args:
        current_value: Current period value
        previous_value: Previous period value
        
    Returns:
        Dictionary with growth calculations
    """
    if previous_value == 0:
        return {"error": "Cannot calculate growth rate with zero previous value"}
    
    growth_rate = ((current_value - previous_value) / previous_value) * 100
    absolute_change = current_value - previous_value
    
    return {
        "growth_rate_percent": round(growth_rate, 2),
        "absolute_change": round(absolute_change, 2),
        "current_value": current_value,
        "previous_value": previous_value,
        "trend": "increasing" if growth_rate > 0 else "decreasing" if growth_rate < 0 else "stable"
    }

# Create business analytics agent
analytics_agent = Agent(
    system_prompt="""
    You are a business analytics assistant with access to sales data.
    
    CAPABILITIES:
    - Query sales database with flexible filters
    - Calculate growth rates and trends
    - Provide business insights and recommendations
    - Create summaries and reports
    
    ANALYSIS APPROACH:
    1. Gather relevant data based on user query
    2. Perform calculations and identify trends
    3. Provide actionable insights
    4. Suggest follow-up questions or deeper analysis
    
    ALWAYS:
    - Show your data sources and calculations
    - Provide context for numbers (good/bad/normal)
    - Suggest business implications
    - Offer to drill down into specific areas
    """,
    tools=[query_sales_database, calculate_growth_rate]
)

# Test business queries
business_queries = [
    "Show me electronics sales for January 2024",
    "What was our average transaction amount last month?",
    "Compare this month's sales to last month and calculate growth rate",
    "Find all transactions over $200 in the electronics category"
]

for query in business_queries:
    print(f"\n{'='*50}")
    print(f"Query: {query}")
    print(f"{'='*50}")
    response = analytics_agent(query)
    print(response)
```

### Tool Development Best Practices

#### 1. **Clear Documentation**

```python
@tool
def calculate_loan_payment(
    principal: float,
    annual_rate: float, 
    years: int
) -> dict:
    """
    Calculate monthly loan payment using standard amortization formula.
    
    Args:
        principal: Loan amount in dollars (e.g., 250000 for $250,000)
        annual_rate: Annual interest rate as percentage (e.g., 5.5 for 5.5%)
        years: Loan term in years (e.g., 30 for 30-year mortgage)
        
    Returns:
        Dictionary containing:
        - monthly_payment: Monthly payment amount
        - total_paid: Total amount paid over loan term
        - total_interest: Total interest paid
        
    Example:
        calculate_loan_payment(250000, 5.5, 30)
        # Returns payment info for $250k loan at 5.5% for 30 years
    """
    # Implementation here...
```

#### 2. **Error Handling**

```python
@tool
def divide_numbers(a: float, b: float) -> dict:
    """Divide two numbers with proper error handling."""
    try:
        if b == 0:
            return {
                "error": "Division by zero is not allowed",
                "suggestion": "Please provide a non-zero divisor"
            }
        
        result = a / b
        return {
            "result": result,
            "calculation": f"{a} ÷ {b} = {result}"
        }
    except Exception as e:
        return {
            "error": f"Calculation failed: {str(e)}",
            "inputs": {"a": a, "b": b}
        }
```

#### 3. **Input Validation**

```python
from typing import Union
import re

@tool
def validate_email(email: str) -> dict:
    """
    Validate email address format and provide feedback.
    
    Args:
        email: Email address to validate
        
    Returns:
        Dictionary with validation results and suggestions
    """
    if not isinstance(email, str):
        return {"valid": False, "error": "Email must be a string"}
    
    if not email.strip():
        return {"valid": False, "error": "Email cannot be empty"}
    
    # Basic email regex pattern
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    if re.match(pattern, email):
        return {
            "valid": True,
            "email": email,
            "domain": email.split('@')[1],
            "local_part": email.split('@')[0]
        }
    else:
        return {
            "valid": False,
            "error": "Invalid email format",
            "suggestion": "Email should be in format: user@domain.com"
        }
```

#### 4. **Tool Composition**

```python
# Create specialized agents with different tool combinations

# Financial advisor agent
financial_agent = Agent(
    system_prompt="You are a financial advisor assistant.",
    tools=[
        calculate_loan_payment,
        calculate_growth_rate,
        query_sales_database
    ]
)

# Data analysis agent  
data_agent = Agent(
    system_prompt="You are a data analysis assistant.",
    tools=[
        query_sales_database,
        calculate_growth_rate,
        HTTPRequestTool()
    ]
)

# Customer service agent
service_agent = Agent(
    system_prompt="You are a customer service assistant.",
    tools=[
        validate_email,
        query_sales_database,
        CurrentTimeTool()
    ]
)
```

### Tool Testing and Debugging

```python
def test_tool_functionality():
    """Test tools independently before using in agents"""
    
    # Test temperature conversion
    result = fahrenheit_to_celsius(98.6)
    assert abs(result - 37.0) < 0.1, f"Expected ~37°C, got {result}"
    print("✅ Temperature conversion working")
    
    # Test email validation
    valid_email = validate_email("user@example.com")
    assert valid_email["valid"] == True, "Valid email failed validation"
    
    invalid_email = validate_email("invalid-email")
    assert invalid_email["valid"] == False, "Invalid email passed validation"
    print("✅ Email validation working")
    
    # Test error handling
    division_error = divide_numbers(10, 0)
    assert "error" in division_error, "Division by zero should return error"
    print("✅ Error handling working")
    
    print("All tool tests passed!")

# Run tests before deploying
test_tool_functionality()
```

### Model Context Protocol (MCP) Integration

**What is MCP?**
Model Context Protocol is an open standard that allows AI agents to discover, connect to, and use tools from different providers. Think of it as a "universal translator" for AI tools.

**Benefits of MCP:**
- **Reusable Tools**: Create tools once, use across multiple agents
- **Standardized Interface**: Consistent way to expose tool capabilities
- **Scalable Architecture**: Independent servers can host specialized tools
- **Community Ecosystem**: Share and discover tools from other developers

#### MCP Architecture Components

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Strands       │    │   MCP Server    │    │   MCP Tools     │
│   Agent         │◄──►│   (FastMCP)     │◄──►│   (Functions)   │
│   (MCP Client)  │    │                 │    │                 │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

1. **MCP Client** (built into Strands): Handles protocol communication
2. **MCP Server** (your code): Hosts and manages tools via standard API
3. **MCP Tools** (your functions): The actual functionality agents can use

#### Creating Your First MCP Server

```python
# calculator_server.py
from fastmcp import FastMCP
import threading
import time

# Create MCP server instance
mcp = FastMCP("Calculator Server")

@mcp.tool()
def add(a: float, b: float) -> float:
    """
    Add two numbers together.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        Sum of a and b
    """
    return a + b

@mcp.tool()
def subtract(a: float, b: float) -> float:
    """
    Subtract second number from first number.
    
    Args:
        a: First number (minuend)
        b: Second number (subtrahend)
        
    Returns:
        Difference (a - b)
    """
    return a - b

@mcp.tool()
def multiply(a: float, b: float) -> float:
    """
    Multiply two numbers together.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        Product of a and b
    """
    return a * b

@mcp.tool()
def divide(a: float, b: float) -> dict:
    """
    Divide first number by second number.
    
    Args:
        a: Dividend
        b: Divisor
        
    Returns:
        Dictionary with result or error message
    """
    if b == 0:
        return {
            "error": "Cannot divide by zero",
            "suggestion": "Please provide a non-zero divisor"
        }
    
    return {
        "result": a / b,
        "calculation": f"{a} ÷ {b} = {a/b}"
    }

def start_calculator_server():
    """Start the MCP server in a separate thread"""
    mcp.run(transport="http", port=8000)

if __name__ == "__main__":
    print("Starting Calculator MCP Server on http://localhost:8000")
    start_calculator_server()
```

#### Using MCP Tools in Strands Agents

```python
# calculator_client.py
from strands import Agent
from strands.tools.mcp import MCPClient
import threading
import time

# Import and start the MCP server
from calculator_server import start_calculator_server

def run_calculator_example():
    # Start MCP server in background thread
    server_thread = threading.Thread(target=start_calculator_server, daemon=True)
    server_thread.start()
    
    # Give server time to start
    time.sleep(2)
    
    # Create MCP client to connect to our server
    mcp_client = MCPClient("http://localhost:8000")
    
    # Create agent with MCP tools
    calculator_agent = Agent(
        system_prompt="""
        You are a helpful calculator assistant with access to basic arithmetic operations.
        
        CAPABILITIES:
        - Addition, subtraction, multiplication, division
        - Handle complex multi-step calculations
        - Explain your calculation steps
        - Handle errors gracefully (like division by zero)
        
        RESPONSE FORMAT:
        1. Show the calculation you're performing
        2. Use the appropriate tool
        3. Explain the result
        4. Offer to help with follow-up calculations
        """,
        tools=mcp_client.get_tools()
    )
    
    # Test calculations
    test_queries = [
        "What is 15 * 23?",
        "Calculate (100 + 50) / 3",
        "What happens if I divide 10 by 0?",
        "I need to calculate the area of a rectangle that's 12.5 feet by 8.3 feet"
    ]
    
    for query in test_queries:
        print(f"\n{'='*50}")
        print(f"Query: {query}")
        print(f"{'='*50}")
        response = calculator_agent(query)
        print(response)

if __name__ == "__main__":
    run_calculator_example()
```

#### Advanced MCP Server Example

```python
# employee_data_server.py
from fastmcp import FastMCP
import json
import random
from typing import List, Dict

mcp = FastMCP("Employee Data Server")

# Mock employee database
EMPLOYEES = [
    {"id": 1, "name": "Alice Johnson", "skills": ["Python", "Machine Learning", "Data Analysis"]},
    {"id": 2, "name": "Bob Smith", "skills": ["JavaScript", "React", "Node.js"]},
    {"id": 3, "name": "Carol Davis", "skills": ["Python", "Django", "PostgreSQL"]},
    {"id": 4, "name": "David Wilson", "skills": ["Machine Learning", "TensorFlow", "Statistics"]},
    {"id": 5, "name": "Eva Martinez", "skills": ["React", "TypeScript", "GraphQL"]},
]

SKILLS = ["Python", "JavaScript", "Machine Learning", "React", "Node.js", 
          "Django", "PostgreSQL", "TensorFlow", "Statistics", "TypeScript", "GraphQL"]

@mcp.tool()
def get_all_skills() -> List[str]:
    """
    Get list of all possible skills that employees may have.
    
    Returns:
        List of skill names
    """
    return SKILLS

@mcp.tool()
def get_employees_with_skill(skill: str) -> List[Dict]:
    """
    Find employees who have a specific skill.
    
    Args:
        skill: The skill to search for (case-insensitive)
        
    Returns:
        List of employees with their details who have the specified skill
    """
    skill_lower = skill.lower()
    matching_employees = []
    
    for employee in EMPLOYEES:
        employee_skills_lower = [s.lower() for s in employee["skills"]]
        if skill_lower in employee_skills_lower:
            matching_employees.append({
                "id": employee["id"],
                "name": employee["name"],
                "skills": employee["skills"]
            })
    
    return matching_employees

@mcp.tool()
def get_employee_by_name(name: str) -> Dict:
    """
    Find employee by name (partial matching supported).
    
    Args:
        name: Employee name or partial name to search for
        
    Returns:
        Employee details or error message if not found
    """
    name_lower = name.lower()
    
    for employee in EMPLOYEES:
        if name_lower in employee["name"].lower():
            return employee
    
    return {
        "error": f"No employee found matching '{name}'",
        "suggestion": "Try searching by first name or last name only"
    }

@mcp.tool()
def get_skill_statistics() -> Dict:
    """
    Get statistics about skill distribution across employees.
    
    Returns:
        Dictionary with skill counts and percentages
    """
    skill_counts = {}
    total_employees = len(EMPLOYEES)
    
    for employee in EMPLOYEES:
        for skill in employee["skills"]:
            skill_counts[skill] = skill_counts.get(skill, 0) + 1
    
    # Calculate percentages and sort by popularity
    skill_stats = []
    for skill, count in skill_counts.items():
        percentage = (count / total_employees) * 100
        skill_stats.append({
            "skill": skill,
            "employee_count": count,
            "percentage": round(percentage, 1)
        })
    
    # Sort by count (most popular first)
    skill_stats.sort(key=lambda x: x["employee_count"], reverse=True)
    
    return {
        "total_employees": total_employees,
        "total_unique_skills": len(skill_counts),
        "skill_breakdown": skill_stats
    }

if __name__ == "__main__":
    print("Starting Employee Data MCP Server on http://localhost:8001")
    mcp.run(transport="http", port=8001)
```

#### Multiple MCP Servers Example

```python
# multi_server_client.py
from strands import Agent
from strands.tools.mcp import MCPClient
import threading
import time

# Import servers
from calculator_server import start_calculator_server
from employee_data_server import mcp as employee_server

def start_employee_server():
    """Start employee data server"""
    employee_server.run(transport="http", port=8001)

def run_multi_server_example():
    # Start both MCP servers
    calc_thread = threading.Thread(target=start_calculator_server, daemon=True)
    emp_thread = threading.Thread(target=start_employee_server, daemon=True)
    
    calc_thread.start()
    emp_thread.start()
    
    # Wait for servers to start
    time.sleep(3)
    
    # Create clients for both servers
    calc_client = MCPClient("http://localhost:8000")
    emp_client = MCPClient("http://localhost:8001")
    
    # Combine tools from both servers
    all_tools = calc_client.get_tools() + emp_client.get_tools()
    
    # Create comprehensive agent
    multi_agent = Agent(
        system_prompt="""
        You are a comprehensive business assistant with access to:
        
        CALCULATION TOOLS:
        - Basic arithmetic operations
        - Multi-step calculations
        
        EMPLOYEE DATA TOOLS:
        - Search employees by skills
        - Find employee information
        - Generate skill statistics and reports
        
        CAPABILITIES:
        - Answer questions about team composition
        - Calculate project costs, timelines, etc.
        - Provide data-driven insights about workforce
        - Help with resource planning and allocation
        
        APPROACH:
        1. Understand what information/calculation is needed
        2. Use appropriate tools to gather data
        3. Perform any necessary calculations
        4. Provide comprehensive, actionable insights
        """,
        tools=all_tools
    )
    
    # Test complex queries that use multiple tools
    complex_queries = [
        "How many employees know Python? What percentage of our team is that?",
        "If I need a team of 3 developers for a React project, and each developer costs $100/hour for 40 hours, what's the total cost?",
        "Show me skill statistics for our team and calculate the average number of skills per employee",
        "Find employees with Machine Learning skills and calculate how much it would cost to have them work on a 2-week project at $120/hour, 40 hours per week"
    ]
    
    for query in complex_queries:
        print(f"\n{'='*60}")
        print(f"Query: {query}")
        print(f"{'='*60}")
        response = multi_agent(query)
        print(response)

if __name__ == "__main__":
    run_multi_server_example()
```

#### MCP Best Practices

**1. Server Organization**
```python
# ✅ Good: Organize related tools in same server
class FinancialMCPServer:
    def __init__(self):
        self.mcp = FastMCP("Financial Tools")
        self._register_tools()
    
    def _register_tools(self):
        @self.mcp.tool()
        def calculate_loan_payment(principal, rate, years):
            # Implementation
            pass
        
        @self.mcp.tool()
        def calculate_roi(initial, final):
            # Implementation  
            pass

# ❌ Bad: Mix unrelated tools in same server
# Don't put financial tools and image processing in same server
```

**2. Error Handling**
```python
@mcp.tool()
def robust_calculation(value: float, operation: str) -> dict:
    """Perform calculation with comprehensive error handling"""
    try:
        if operation == "sqrt":
            if value < 0:
                return {
                    "error": "Cannot calculate square root of negative number",
                    "suggestion": "Use absolute value or complex number operations"
                }
            result = value ** 0.5
        else:
            return {"error": f"Unknown operation: {operation}"}
        
        return {
            "success": True,
            "result": result,
            "operation": operation,
            "input": value
        }
    except Exception as e:
        return {
            "error": f"Calculation failed: {str(e)}",
            "operation": operation,
            "input": value
        }
```

**3. Tool Discovery**
```python
# Make tools discoverable with good descriptions
@mcp.tool()
def analyze_sales_data(
    start_date: str,
    end_date: str, 
    region: str = "all",
    product_category: str = "all"
) -> dict:
    """
    Analyze sales performance for specified time period and filters.
    
    This tool provides comprehensive sales analysis including:
    - Total revenue and transaction counts
    - Average order value and trends
    - Top performing products and categories
    - Regional performance comparisons
    - Growth rates compared to previous periods
    
    Args:
        start_date: Analysis start date (YYYY-MM-DD format)
        end_date: Analysis end date (YYYY-MM-DD format)
        region: Geographic region filter (default: "all")
        product_category: Product category filter (default: "all")
        
    Returns:
        Comprehensive sales analysis report with metrics and insights
        
    Example:
        analyze_sales_data("2024-01-01", "2024-01-31", "North America", "Electronics")
    """
    # Implementation here
```

## AWS Services Integration

### Setting Up AWS Credentials

Before using AWS services, configure your credentials:

```bash
# Option 1: AWS CLI
aws configure

# Option 2: Environment variables
export AWS_ACCESS_KEY_ID=your_access_key
export AWS_SECRET_ACCESS_KEY=your_secret_key
export AWS_DEFAULT_REGION=us-east-1
```

### Required IAM Permissions

For the examples in this guide, ensure your AWS user has these permissions:
- S3: `s3:ListBucket`, `s3:ListAllMyBuckets`
- DynamoDB: `dynamodb:DescribeTable`, `dynamodb:Query`, `dynamodb:Scan`

### Using the useAWS Tool

```python
from strands import Agent
from strands_tools import UseAWSTool

# Create agent with AWS capabilities
agent = Agent(
    system_prompt="You are an AWS assistant that can help manage AWS resources.",
    tools=[UseAWSTool()]
)

# List S3 buckets
query = "List the S3 buckets in my account"
response = agent(query)
print(response)
```

### DynamoDB Integration Example

```python
# Query DynamoDB table
query = """
Query the DynamoDB table called 'user_profiles' and get all items for user ID 'user123' 
in the us-west-2 region. Please show me the results in a readable format.
"""
response = agent(query)
print(response)

# More complex query
query = """
Find all users in the 'user_profiles' table that have a status equal to 'active' 
and show their names and email addresses.
"""
response = agent(query)
print(response)
```

## Multi-Agent Systems (Graph, Swarm, and A2A)

> **2026 update:** earlier versions of this guide described "A2A
> communication" using an `A2AService`/`A2AClient` API that never existed
> in the SDK. This section now covers the three real native multi-agent
> primitives - `Graph`, `Swarm`, and the actual A2A protocol
> (`A2AServer`/`A2AAgent`) - see `labs/lab-06-agent-communication/` for
> complete, runnable examples of all three.

### Choosing a Pattern

| Pattern | Use when... |
|---------|--------------|
| **Graph** (`strands.multiagent.GraphBuilder`) | You know the exact dependency order ahead of time |
| **Swarm** (`strands.multiagent.Swarm`) | Agents should autonomously decide who acts next |
| **A2A** (`strands.multiagent.a2a.A2AServer` / `strands.agent.a2a_agent.A2AAgent`) | The specialist agent runs in a different process/service |

### Building a Multi-Agent System with Graph

```python
from strands import Agent
from strands.multiagent import GraphBuilder

employee_agent = Agent(
    name="employee_data",
    system_prompt="You must abbreviate employee first names and list all their skills.",
    tools=mcp_client.list_tools_sync(),  # e.g. an MCP server with employee data
)

hr_agent = Agent(
    name="hr_coordinator",
    system_prompt="You are an HR assistant that helps find employees with specific skills.",
)

builder = GraphBuilder()
builder.add_node(employee_agent, "employee")
builder.add_node(hr_agent, "hr")
builder.add_edge("employee", "hr")
graph = builder.build()

result = graph("Find employees who have skills related to AI programming")
print(result.status, result.results["hr"].result)
```

### Real Cross-Process A2A

```python
# Server process
from strands import Agent
from strands.multiagent.a2a import A2AServer

def create_agent(context_id: str) -> Agent:
    return Agent(name="employee_data", tools=mcp_client.list_tools_sync(), callback_handler=None)

A2AServer(agent_factory=create_agent, host="127.0.0.1", port=9000).serve()

# Client process
from strands.agent.a2a_agent import A2AAgent

employee_agent = A2AAgent(endpoint="http://127.0.0.1:9000")
result = employee_agent("Find employees who have skills related to AI programming")
print(result.message)
```

Install the A2A extras before using `A2AServer`/`A2AAgent`:
```bash
pip install 'strands-agents[a2a]'
```

### Multi-Agent Best Practices

1. **Clear Agent Roles**: Define specific responsibilities for each agent
2. **Effective Delegation**: Ensure coordinators know when and how to delegate
3. **Context Preservation**: Maintain relevant context when passing information
4. **Robust Error Handling**: Handle cases where agents are unavailable
5. **Optimized Communication**: Minimize agent-to-agent calls to reduce latency
6. **Monitor Performance**: Track your agent network to identify bottlenecks

## Observability and Evaluation

### Setting Up Langfuse for Observability

Langfuse provides comprehensive observability for your agents:

```python
from langfuse import Langfuse
from strands import Agent

# Initialize Langfuse client
langfuse = Langfuse(
    public_key="your_public_key",
    secret_key="your_secret_key",
    host="https://cloud.langfuse.com"
)

# Create agent with tracing
agent = Agent(
    system_prompt="You are a restaurant recommendation assistant.",
    tools=[search_restaurants_tool],
    trace_attributes={
        "user_id": "user123",
        "session_id": "session456",
        "tags": ["restaurant", "recommendation"]
    }
)
```

### Building a RAG System with Evaluation

#### Vector Database Setup

```python
import chromadb
from langchain.document_loaders import Docx2txtLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import BedrockEmbeddings

# Load documents
loader = Docx2txtLoader("restaurant_data/")
documents = loader.load()

# Split documents into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)
chunks = text_splitter.split_documents(documents)

# Create embeddings
embeddings = BedrockEmbeddings(
    model_id="amazon.titan-embed-text-v1"
)

# Create vector database
vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings
)
```

#### Custom Search Tool

```python
from strands import tool

@tool
def search_restaurants(query: str) -> str:
    """Search for restaurant information based on user query."""
    results = vectorstore.similarity_search(query, k=3)
    return "\n".join([doc.page_content for doc in results])

# Create RAG agent
rag_agent = Agent(
    system_prompt="You are a helpful restaurant recommendation assistant.",
    tools=[search_restaurants],
    trace_attributes={
        "user_id": "user123",
        "session_id": f"session_{random.randint(1000, 9999)}",
        "tags": ["restaurant", "rag"]
    }
)
```

### Evaluation with Ragas

```python
from ragas.metrics import AspectCritique, RubricsScore, ContextRelevance, ResponseGroundedness
from ragas.llms import LangchainLLMWrapper

# Set up evaluator LLM
evaluator_llm = LangchainLLMWrapper(your_llm_model)

# Define evaluation metrics
brand_voice_metric = AspectCritique(
    name="brand_voice",
    definition="Returns 1 if the agent's communication is friendly, approachable, helpful, clear, and consistent, otherwise returns 0.",
    llm=evaluator_llm
)

rubric_score_metric = RubricsScore(
    name="menu_suggestion",
    rubrics={
        -1: "Customer asks for something not on menu and agent doesn't suggest alternatives",
        0: "Customer asks for something on menu or conversation not about food",
        1: "Customer asks for something not on menu and agent suggests alternatives"
    },
    llm=evaluator_llm
)

# RAG-specific metrics
context_relevance = ContextRelevance(llm=evaluator_llm)
response_groundedness = ResponseGroundedness(llm=evaluator_llm)

# Run evaluation
evaluation_results = evaluate_agent_responses(
    traces=langfuse_traces,
    metrics=[brand_voice_metric, rubric_score_metric, context_relevance, response_groundedness]
)
```

## Newer SDK Capabilities (2026 update)

The sections above cover the fundamentals (Labs 1-12). The Strands SDK
has since grown several additional capability areas, each with a full
hands-on lab under `labs/`:

### Hooks & Interrupts (Lab 13)
Intercept the agent loop at defined lifecycle points (before/after model
calls, before/after tool calls) with typed event objects - and pause the
entire agent loop for human approval via interrupts:
```python
from strands import Agent
from strands.hooks import BeforeToolCallEvent

def log_before_tool_call(event: BeforeToolCallEvent) -> None:
    print(f"About to call: {event.tool_use['name']}")

agent = Agent()
agent.add_hook(log_before_tool_call, BeforeToolCallEvent)
```

### Sandboxed Execution (Lab 14)
Give an agent a safe execution environment for shell commands and file
I/O, without exposing your host machine to model-generated commands:
```python
from strands import Agent
from strands.sandbox.docker import DockerSandbox

agent = Agent(sandbox=DockerSandbox(container="agent-workspace"))
# sandbox_shell and sandbox_file_editor tools are auto-vended
```

### Plugins & Interventions (Lab 15)
Package reusable capabilities (Skills for on-demand reference knowledge,
Steering for just-in-time behavioral guidance) and enforce declarative,
role-based tool authorization (Cedar):
```python
from strands import Agent, AgentSkills
from strands.vended_interventions.cedar import CedarAuthorization

agent = Agent(
    plugins=[AgentSkills(skills="./skills/")],
    interventions=[CedarAuthorization(policies='permit(principal, action == Action::"search", resource);')],
)
```

### Sessions & Snapshots (Lab 16)
Persist conversations automatically across restarts, or take manual
checkpoints for rollback/branching:
```python
from strands import Agent
from strands.session.file_session_manager import FileSessionManager

agent = Agent(session_manager=FileSessionManager(session_id="user-123"))
snapshot = agent.take_snapshot(preset="session")  # manual checkpoint
```

### Bidirectional Streaming / Voice Agents (Lab 17)
Build real-time, continuously-streaming voice or text conversations with
`BidiAgent`, distinct from the standard request-response `Agent`:
```python
from strands.bidi import BidiAgent
from strands.bidi.io import AudioIO
from strands.bidi.models import BedrockNovaSonicModel

audio_io = AudioIO()
agent = BidiAgent(model=BedrockNovaSonicModel(model_id="amazon.nova-2-sonic-v1:0"))
await agent.run(inputs=[audio_io.input()], outputs=[audio_io.output()])
```

### Strands Evals SDK (Lab 7 basics, Lab 18 deep dive)
A dedicated evaluation SDK (`strands-agents-evals`) for output quality,
tool-usage trajectories, deterministic CI checks, and adversarial
red-teaming:
```python
from strands_evals import Case, Experiment, eval_task
from strands_evals.evaluators import OutputEvaluator

@eval_task()
def get_response():
    return Agent(callback_handler=None)

report = Experiment(
    cases=[Case(name="c1", input="Capital of France?", expected_output="Paris")],
    evaluators=[OutputEvaluator(rubric="Score 1.0 if accurate, else lower.")],
).run_evaluations(get_response)
```

See the individual lab READMEs (`labs/lab-13-hooks-interrupts/` through
`labs/lab-18-strands-evals-deep-dive/`) for complete, runnable examples of
every capability above.

## Best Practices

### Security and Configuration

1. **Use Environment Variables**: Store API keys and secrets in `.env` files
2. **Principle of Least Privilege**: Grant only necessary permissions
3. **Never Hardcode Secrets**: Use secure configuration management
4. **Regular Key Rotation**: Implement key rotation policies

### Performance Optimization

1. **Choose Appropriate Models**: Balance cost, speed, and capability
2. **Implement Caching**: Cache frequently used responses
3. **Monitor Usage**: Track API calls and costs
4. **Use Streaming**: Enable streaming for better user experience

### Error Handling and Debugging

1. **Comprehensive Logging**: Log all agent interactions
2. **Graceful Degradation**: Handle service failures gracefully
3. **Input Validation**: Validate all inputs at entry points
4. **Error Boundaries**: Implement error boundaries for robustness

### Testing and Validation

1. **Unit Testing**: Test individual components
2. **Integration Testing**: Test agent workflows end-to-end
3. **Performance Testing**: Test under load conditions
4. **A/B Testing**: Compare different agent configurations

### Production Deployment

1. **Container Deployment**: Use Docker for consistent environments
2. **Load Balancing**: Distribute traffic across multiple instances
3. **Health Checks**: Implement health monitoring
4. **Backup Strategies**: Plan for disaster recovery

## Troubleshooting Common Issues

### Model Provider Issues

- **Authentication Errors**: Verify API keys and permissions
- **Rate Limiting**: Implement exponential backoff
- **Model Availability**: Check model access in provider console

### Tool Integration Issues

- **Permission Errors**: Verify AWS credentials and IAM policies
- **Network Issues**: Check connectivity to external services
- **Tool Conflicts**: Ensure tools don't interfere with each other

### Performance Issues

- **High Latency**: Optimize model selection and tool usage
- **Memory Issues**: Monitor resource usage and implement limits
- **Cost Overruns**: Set up billing alerts and usage monitoring

## Conclusion

Strands Agents provides a powerful, flexible framework for building production-ready AI agents. By following this guide, you can:

- Create specialized agents for specific domains
- Integrate with multiple model providers
- Extend capabilities with tools and external services
- Build multi-agent systems using native Graph, Swarm, and A2A primitives
- Implement proper observability and evaluation with native OpenTelemetry and the Strands Evals SDK
- Control agent behavior precisely with Hooks, Interrupts, Plugins, and Interventions
- Run agent-generated code and commands safely with Sandboxes
- Persist and restore agent state with Sessions and Snapshots
- Build real-time voice and text conversational experiences with Bidirectional Streaming

The key to success with Strands Agents is to start simple, iterate quickly, and gradually add complexity as your requirements evolve. Focus on clear system prompts, appropriate tool selection, and comprehensive testing to build reliable, production-ready agents. As your agents grow more complex, reach for the newer capabilities in this guide - Hooks, Interventions, Sessions, and Sandboxes - before hand-rolling equivalents in application code.

---

*This guide was last substantially updated in 2026 to reflect the current
Strands Agents SDK (Python v1.58.0; see MAINTAINERS.md for the verification record). If you're reading
a cached or older copy, cross-check against
[strandsagents.com](https://strandsagents.com) or the SDK's own
`https://strandsagents.com/llms.txt` for the latest API surface, since
this ecosystem moves quickly.*
