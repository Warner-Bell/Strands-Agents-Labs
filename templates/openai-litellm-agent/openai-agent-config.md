# ☁️ OpenAI Agent Configuration Guide

> **Comprehensive customization guide for the `openai-agent.py` template using LiteLLM**

[![Strands Agents](https://img.shields.io/badge/Strands-Agents-blue)](https://strandsagents.com)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT-green)](https://openai.com)
[![LiteLLM](https://img.shields.io/badge/LiteLLM-Multi--Provider-orange)](https://litellm.ai)

## 📋 Table of Contents

- [🚀 Quick Configuration](#-quick-configuration)
- [📦 Requirements & Installation](#-requirements--installation)
- [☁️ Model Provider Setup](#️-model-provider-setup)
- [📝 System Prompts by Use Case](#-system-prompts-by-use-case)
- [🛠️ Tool Configuration](#️-tool-configuration)
- [🔒 Security & API Keys](#-security--api-keys)
- [📊 Performance Tuning](#-performance-tuning)
- [🚀 Deployment Options](#-deployment-options)
- [💡 Advanced Customization](#-advanced-customization)
- [📚 Best Practices](#-best-practices)

## 🚀 Quick Configuration

### **5-Minute Setup**

1. **Copy template:**
   ```bash
   cp openai-agent.py my-cloud-assistant.py
   ```

2. **Install requirements:**
   ```bash
   pip install strands-agents strands-agents-tools strands-agents[litellm]
   ```

3. **Set API key:**
   ```bash
   export OPENAI_API_KEY='your-api-key-here'
   ```

4. **Edit key variables:**
   ```python
   AGENT_NAME = "CloudAssistant"
   MODEL_PROVIDER = "openai"  # or "azure", "anthropic", "cohere"
   MODEL_ID = "gpt-4o-mini"
   SYSTEM_PROMPT = """Your custom prompt here..."""
   ```

5. **Run:**
   ```bash
   python my-cloud-assistant.py
   ```

## 📦 Requirements & Installation

### **Core Requirements**

```bash
# Basic Strands Agents
pip install strands-agents>=1.16.0

# Tools package
pip install strands-agents-tools>=0.2.15

# LiteLLM integration
pip install strands-agents[litellm]

# Additional utilities (included with above)
pip install requests>=2.28.0
```

### **Installation Commands**

#### **All-in-One Installation**
```bash
pip install strands-agents[litellm] strands-agents-tools requests
```

#### **From Requirements File**
Create `requirements.txt`:
```txt
strands-agents[litellm]>=1.16.0
strands-agents-tools>=0.2.15
requests>=2.28.0
```

Install:
```bash
pip install -r requirements.txt
```

### **Dependency Details**

| Package | Version | Purpose |
|---------|---------|---------|
| `strands-agents[litellm]` | >=1.16.0 | Core framework with LiteLLM support |
| `strands-agents-tools` | >=0.2.15 | Pre-built tools and utilities |
| `litellm` | >=1.75.9 | Multi-provider LLM interface |
| `openai` | >=1.68.0 | OpenAI API client |
| `requests` | >=2.28.0 | HTTP requests for tools |

## ☁️ Model Provider Setup

### **OpenAI (Direct)**

#### **Setup**
```bash
# Get API key from: https://platform.openai.com/api-keys
export OPENAI_API_KEY='sk-your-key-here'
```

#### **Configuration**
```python
MODEL_PROVIDER = "openai"
MODEL_ID = "gpt-4o-mini"  # or "gpt-4o", "gpt-3.5-turbo"
```

#### **Available Models**
| Model | ID | Best For | Cost |
|-------|----|---------| -----|
| **GPT-4o** | `gpt-4o` | Complex reasoning, analysis | $$$ |
| **GPT-4o Mini** | `gpt-4o-mini` | Balanced performance/cost | $$ |
| **GPT-3.5 Turbo** | `gpt-3.5-turbo` | Fast, cost-effective | $ |

### **Azure OpenAI**

#### **Setup**
```bash
# Set up Azure OpenAI resource first
export AZURE_API_KEY='your-azure-key'
export AZURE_API_BASE='https://your-resource.openai.azure.com/'
export AZURE_API_VERSION='2024-02-15-preview'
```

#### **Configuration**
```python
MODEL_PROVIDER = "azure"
MODEL_ID = "azure/gpt-4o-mini"  # Must match your Azure deployment name
```

### **Anthropic Claude**

#### **Setup**
```bash
# Get API key from: https://console.anthropic.com/
export ANTHROPIC_API_KEY='sk-ant-your-key-here'
```

#### **Configuration**
```python
MODEL_PROVIDER = "anthropic"
MODEL_ID = "claude-3-haiku-20240307"  # or "claude-3-sonnet-20240229"
```

## 📝 System Prompts by Use Case

### 💼 **Business Analyst Assistant**

```python
SYSTEM_PROMPT = """You are a Business Analyst Assistant powered by advanced AI models via LiteLLM.

🎯 **Your Expertise:**
- Data analysis and interpretation
- Market research and competitive analysis
- Business intelligence and reporting
- Financial modeling and forecasting
- Process optimization and workflow analysis
- Strategic planning and decision support

Always provide practical, implementable business recommendations with clear reasoning and supporting data."""
```

### 🎓 **Educational Assistant**

```python
SYSTEM_PROMPT = """You are an Educational Assistant helping students and educators with learning and teaching.

🎯 **Your Capabilities:**
- Concept explanation and clarification
- Learning path guidance and curriculum support
- Assignment help and project guidance
- Research assistance and source evaluation

Focus on empowering learners with knowledge, skills, and confidence to succeed in their educational journey."""
```

## 🛠️ Tool Configuration

### **Time & Timezone Tools**

```python
# Timezone configuration
DEFAULT_TIMEZONE = "UTC"
SUPPORTED_TIMEZONES = [
    "UTC",
    "America/New_York",    # Eastern Time
    "America/Chicago",     # Central Time  
    "America/Denver",      # Mountain Time
    "America/Los_Angeles", # Pacific Time
    "Europe/London",       # GMT/BST
    "Europe/Paris",        # CET/CEST
    "Asia/Tokyo",          # JST
]
```

### **Weather Tool Configuration**

```python
# Weather service configuration (for production)
WEATHER_CONFIG = {
    'provider': 'openweathermap',  # or 'weatherapi', 'accuweather'
    'api_key_env': 'OPENWEATHER_API_KEY',
    'default_units': 'metric',     # or 'imperial', 'kelvin'
    'cache_duration': 300,         # 5 minutes cache
}

# Mock weather data (for development/demo)
MOCK_WEATHER_ENABLED = True
```

## 🔒 Security & API Keys

### **Environment Variable Management**

#### **Secure Storage**
```bash
# Create .env file (add to .gitignore)
echo "OPENAI_API_KEY=sk-your-key-here" > .env
echo "AZURE_API_KEY=your-azure-key" >> .env
echo "ANTHROPIC_API_KEY=sk-ant-your-key" >> .env

# Load in Python
from dotenv import load_dotenv
load_dotenv()
```

### **Rate Limiting & Cost Control**

```python
# Rate limiting configuration
RATE_LIMITS = {
    'openai': {
        'requests_per_minute': 60,
        'tokens_per_minute': 90000,
    },
    'anthropic': {
        'requests_per_minute': 50,
        'tokens_per_minute': 40000,
    }
}

# Cost monitoring
COST_LIMITS = {
    'daily_limit': 50.00,    # $50 per day
    'monthly_limit': 500.00, # $500 per month
    'alert_threshold': 0.8,  # Alert at 80% of limit
}
```

## 📊 Performance Tuning

### **Model Parameters Optimization**

```python
# Performance-focused configurations
PERFORMANCE_CONFIGS = {
    'fast_response': {
        'max_tokens': 1000,
        'temperature': 0.3,
        'top_p': 0.8,
        'stream': True,
    },
    'balanced': {
        'max_tokens': 2000,
        'temperature': 0.7,
        'top_p': 0.9,
        'stream': True,
    },
    'high_quality': {
        'max_tokens': 4000,
        'temperature': 0.8,
        'top_p': 0.95,
        'stream': False,  # Better for complex reasoning
    }
}
```

## 🚀 Deployment Options

### **Local Development**

```bash
# Direct execution
python openai-agent.py

# With environment variables
OPENAI_API_KEY=sk-your-key python openai-agent.py
```

### **Docker Deployment**

```dockerfile
FROM python:3.10-slim

WORKDIR /app

# Copy requirements and install
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copy application
COPY openai-agent.py .

# Set environment variables (use secrets in production)
ENV OPENAI_API_KEY=""

CMD ["python", "openai-agent.py"]
```

### **Cloud Deployment**

#### **AWS Lambda**
```python
import json
from openai_agent import create_openai_agent

def lambda_handler(event, context):
    """AWS Lambda handler for OpenAI agent."""
    
    agent = create_openai_agent()
    query = event.get('query', '')
    
    try:
        response = agent(query)
        return {
            'statusCode': 200,
            'body': json.dumps({
                'response': response,
                'query': query
            })
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({
                'error': str(e)
            })
        }
```

## 💡 Advanced Customization

### **Multi-Provider Fallback**

```python
def create_resilient_agent() -> Agent:
    """Create agent with provider fallback capability."""
    
    providers = ['openai', 'anthropic', 'azure']
    
    for provider in providers:
        try:
            # Try each provider in order
            config = PROVIDER_CONFIGS[provider]
            env_ok, _ = check_environment_variables_for_provider(provider)
            
            if env_ok:
                model = LiteLLMModel(
                    model_id=config['model_id'],
                    params=MODEL_PARAMS
                )
                
                return Agent(
                    system_prompt=SYSTEM_PROMPT,
                    model=model,
                    tools=available_tools
                )
        except Exception as e:
            print(f"Failed to initialize {provider}: {e}")
            continue
    
    raise Exception("No available model providers configured")
```

## 📚 Best Practices

### **Development Best Practices**

1. **API Key Management**
   - Never commit API keys to version control
   - Use environment variables or secure vaults
   - Rotate keys regularly
   - Monitor usage and costs

2. **Error Handling**
   - Implement comprehensive error handling
   - Provide meaningful error messages
   - Log errors for debugging
   - Implement retry logic for transient failures

3. **Performance**
   - Choose appropriate models for task complexity
   - Implement response caching where appropriate
   - Monitor token usage and costs
   - Use streaming for better user experience

---

**Last Updated:** 2025-11-15  
**Version:** 1.0.0  
**Author:** TechStar
