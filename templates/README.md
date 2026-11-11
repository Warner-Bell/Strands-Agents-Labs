# 🤖 Strands Agents Templates

> **Production-ready templates for building AI agents with multiple model providers**

[![Strands Agents](https://img.shields.io/badge/Strands-Agents-blue)](https://strandsagents.com)
[![AWS Bedrock](https://img.shields.io/badge/AWS-Bedrock-orange)](https://aws.amazon.com/bedrock/)
[![Ollama](https://img.shields.io/badge/Ollama-Local-green)](https://ollama.com)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT-green)](https://openai.com)
[![Python](https://img.shields.io/badge/Python-3.10+-green)](https://python.org)

## 📋 Overview

This directory contains enterprise-grade templates for creating Strands agents optimized for **cloud** and **local** deployments, supporting various use cases from **enterprise compliance** to **privacy-first processing**.

> 🎓 **New to Strands Agents?** Check out our comprehensive [Lab Exercises](../labs/) for step-by-step learning!

### 🎯 Perfect For
- **Enterprise developers** building customer-specific assistants
- **Government agencies** requiring compliance-first solutions
- **Privacy-focused organizations** needing local processing
- **Educational institutions** needing FERPA-compliant tools
- **Healthcare organizations** requiring HIPAA compliance
- **Development teams** building production AI agents

## 📁 Template Structure

Each agent type is organized in its own directory with complete documentation:

### **AWS Bedrock Agent** (`aws-bedrock-agent/`)
| File | Purpose | Description |
|------|---------|-------------|
| [`default-agent.py`](./aws-bedrock-agent/default-agent.py) | 🚀 **Cloud Template** | Enterprise-grade AWS Bedrock agent |
| [`default-agent-config.md`](./aws-bedrock-agent/default-agent-config.md) | 📖 **Configuration Guide** | Complete setup and customization guide |
| [`architecture.md`](./aws-bedrock-agent/architecture.md) | 🏗️ **Architecture Guide** | Technical architecture and deployment patterns |

### **Local Ollama Agent** (`local-ollama-agent/`)
| File | Purpose | Description |
|------|---------|-------------|
| [`local-agent.py`](./local-ollama-agent/local-agent.py) | 🏠 **Local Template** | Privacy-first local agent with Ollama |
| [`local-agent-config.md`](./local-ollama-agent/local-agent-config.md) | 📖 **Configuration Guide** | Local deployment and privacy setup |
| [`architecture.md`](./local-ollama-agent/architecture.md) | 🏗️ **Architecture Guide** | Local deployment architecture and patterns |

### **OpenAI LiteLLM Agent** (`openai-litellm-agent/`)
| File | Purpose | Description |
|------|---------|-------------|
| [`openai-agent.py`](./openai-litellm-agent/openai-agent.py) | ☁️ **Multi-Provider Template** | Flexible cloud agent with LiteLLM |
| [`openai-agent-config.md`](./openai-litellm-agent/openai-agent-config.md) | 📖 **Configuration Guide** | Multi-provider setup and configuration |
| [`architecture.md`](./openai-litellm-agent/architecture.md) | 🏗️ **Architecture Guide** | Multi-provider architecture and patterns |

## ⚡ Quick Start

> 💡 **First time with Strands?** Start with our [Lab 1: Getting Started](../labs/lab-01-getting-started/) for a guided introduction!

### 🚀 **AWS Bedrock Agent (Enterprise/Government)**
```bash
# Navigate to AWS Bedrock template
cd aws-bedrock-agent

# Copy template
cp default-agent.py my-assistant.py

# Install dependencies
pip install strands-agents strands-agents-tools ddgs boto3

# Configure AWS
aws configure

# Run
python my-assistant.py
```

### 🏠 **Local Ollama Agent (Privacy-First)**
```bash
# Navigate to local template
cd local-ollama-agent

# Copy template
cp local-agent.py my-private-assistant.py

# Install dependencies
pip install strands-agents[ollama] strands-agents-tools

# Install and setup Ollama
curl -fsSL https://ollama.com/install.sh | sh
ollama serve
ollama pull llama3.2:1b

# Run
python my-private-assistant.py
```

### ☁️ **OpenAI LiteLLM Agent (Multi-Provider)**
```bash
# Navigate to OpenAI template
cd openai-litellm-agent

# Copy template
cp openai-agent.py my-cloud-assistant.py

# Install dependencies
pip install strands-agents[litellm] strands-agents-tools

# Set API key
export OPENAI_API_KEY='your-key-here'

# Run
python my-cloud-assistant.py
```

## 🏗️ Architecture Comparison

### **Cloud Architecture (AWS Bedrock)**
```mermaid
graph TD
    A[User Input] --> B[Strands Agent]
    B --> C[AWS Bedrock<br/>Claude 3.7 Sonnet]
    B --> D[Web Search Tool<br/>DuckDuckGo]
    B --> E[Calculator Tool]
    C --> F[AI Response]
    D --> F
    E --> F
    F --> G[Formatted Output]
```

### **Local Architecture (Ollama)**
```mermaid
graph TD
    A[User Input] --> B[Strands Agent]
    B --> C[Ollama Server<br/>Local Models]
    B --> D[File Operations<br/>Read/Write/List]
    B --> E[Text Analysis<br/>Local Processing]
    C --> F[AI Response]
    D --> F
    E --> F
    F --> G[Formatted Output]
```

### **Multi-Provider Architecture (LiteLLM)**
```mermaid
graph TD
    A[User Input] --> B[Strands Agent]
    B --> C[LiteLLM Interface]
    C --> D[OpenAI GPT]
    C --> E[Azure OpenAI]
    C --> F[Anthropic Claude]
    C --> G[Cohere Command]
    B --> H[Time/Weather Tools]
    D --> I[AI Response]
    E --> I
    F --> I
    G --> I
    H --> I
    I --> J[Formatted Output]
```

## 🎨 Use Case Templates

### 🔧 **Enterprise Assistant (AWS Bedrock)**
```python
# aws-bedrock-agent/default-agent.py customization
AGENT_NAME = "EnterpriseAssistant"
SYSTEM_PROMPT = """You are an enterprise AI assistant specializing in business solutions.
Help with analysis, documentation, and strategic recommendations.
Always provide actionable insights and reference best practices."""
```

### 🔒 **Privacy-First Assistant (Local Ollama)**
```python
# local-ollama-agent/local-agent.py customization
AGENT_NAME = "PrivateAssistant"
SYSTEM_PROMPT = """You are a privacy-first AI assistant that processes all data locally.
Never suggest sending data to external services. Focus on local file processing,
analysis, and assistance while maintaining complete data privacy."""
```

### 💼 **Business Analyst (OpenAI LiteLLM)**
```python
# openai-litellm-agent/openai-agent.py customization
AGENT_NAME = "BusinessAnalyst"
MODEL_PROVIDER = "openai"
SYSTEM_PROMPT = """You are a business analyst assistant helping with data analysis,
market research, and business intelligence. Provide actionable insights and
data-driven recommendations."""
```

## 🛠️ Core Features Comparison

| Feature | AWS Bedrock | Local Ollama | OpenAI LiteLLM |
|---------|-------------|--------------|----------------|
| **Privacy** | AWS Secure | 100% Local | Provider dependent |
| **Internet Required** | Yes | No (after setup) | Yes |
| **Cost** | Pay-per-use | Free (after download) | Pay-per-use |
| **Compliance** | Enterprise-grade | Air-gap compatible | Provider dependent |
| **Performance** | High (cloud resources) | Hardware dependent | High (cloud resources) |
| **Scalability** | Auto-scaling | Single machine | Auto-scaling |
| **Setup Complexity** | AWS credentials | Local installation | API keys |
| **Model Selection** | AWS Bedrock models | Ollama models | Multiple providers |

### ✅ **Shared Features**
- **Production Ready** - Comprehensive error handling and validation
- **Highly Customizable** - Modular tool architecture
- **Enterprise Grade** - Professional formatting and responses
- **Multiple Interfaces** - Interactive CLI, single query, module import
- **Security Focused** - Input validation and safe operations

## 🔧 Model Provider Comparison

### **AWS Bedrock Models**
| Model | Use Case | Cost | Speed | Capability |
|-------|----------|------|-------|------------|
| **Claude 3.5 Sonnet** | Complex reasoning, coding | $$$ | Medium | Highest |
| **Claude 3 Haiku** | Simple tasks, fast responses | $ | Fast | Good |
| **Llama 3.2 90B** | Open source alternative | $$ | Medium | High |

### **Ollama Local Models**
| Model | Size | RAM Required | Use Case |
|-------|------|--------------|----------|
| **llama3.2:1b** | 1.3GB | 4GB+ | Quick responses, basic tasks |
| **llama3.2:3b** | 2.0GB | 8GB+ | Balanced performance |
| **llama3.2:7b** | 4.1GB | 16GB+ | High quality responses |
| **mistral:7b** | 4.1GB | 16GB+ | Code and reasoning |

### **OpenAI/LiteLLM Models**
| Model | Provider | Use Case | Cost |
|-------|----------|----------|------|
| **GPT-4o** | OpenAI/Azure | Complex analysis | $$$ |
| **GPT-4o Mini** | OpenAI/Azure | Balanced performance | $$ |
| **Claude 3 Haiku** | Anthropic | Fast responses | $ |
| **Command R+** | Cohere | General purpose | $$ |

## 🔒 Security & Compliance

### **Cloud Security (AWS Bedrock)**
- ✅ **Data Sovereignty** - Your data stays in your AWS account
- ✅ **Compliance Ready** - Supports HIPAA, FERPA, FedRAMP
- ✅ **Enterprise Security** - AWS security controls
- ✅ **Audit Trails** - Complete request logging

### **Local Security (Ollama)**
- ✅ **Complete Privacy** - No data leaves your machine
- ✅ **Air-gap Compatible** - Works offline after setup
- ✅ **No External Dependencies** - Self-contained processing
- ✅ **Full Control** - You own the entire stack

### **Multi-Provider Security (LiteLLM)**
- ✅ **Provider Choice** - Select based on security requirements
- ✅ **API Key Management** - Secure credential handling
- ✅ **Fallback Options** - Multiple provider redundancy
- ✅ **Rate Limiting** - Built-in usage controls

## 📊 Performance & Cost

### **Cost Optimization Tips**

**Cloud (Bedrock/OpenAI):**
- 🎯 Use **smaller models** for simple queries
- 🎯 Set appropriate **max_tokens** limits
- 🎯 Implement **query caching** where possible
- 🎯 Monitor usage with **CloudWatch/dashboards**

**Local (Ollama):**
- 🎯 Choose **smaller models** for basic tasks (1B, 3B)
- 🎯 Use **larger models** for complex reasoning (7B+)
- 🎯 Optimize **hardware** (GPU acceleration)
- 🎯 Manage **model storage** space

## 🚀 Deployment Options

### **Development**
```bash
# All templates support direct execution
python [template-name].py

# Single query mode
python [template-name].py "Your question here"

# Module import
from [template_name] import create_agent
```

### **Production**

#### **Docker**
```dockerfile
FROM python:3.10-slim
COPY . /app
WORKDIR /app
RUN pip install -r requirements.txt
CMD ["python", "agent.py"]
```

#### **AWS Lambda**
```python
def lambda_handler(event, context):
    agent = create_agent()
    response = agent(event.get('query', ''))
    return {'statusCode': 200, 'body': response}
```

#### **Kubernetes**
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: strands-agent
spec:
  replicas: 3
  selector:
    matchLabels:
      app: strands-agent
  template:
    spec:
      containers:
      - name: agent
        image: my-strands-agent:latest
```

## 📚 Additional Resources

### **Learning Path**
- 🎓 **[Complete Lab Exercises](../labs/)** - 12 comprehensive labs from basics to production
- 📖 **[Complete Development Guide](../Docs/Strands_Agents_Complete_Guide.md)** - Comprehensive documentation

### **Documentation**
- 📖 [Strands Agents Documentation](https://strandsagents.com)
- 📖 [AWS Bedrock User Guide](https://docs.aws.amazon.com/bedrock/)
- 📖 [Ollama Documentation](https://ollama.com/docs)
- 📖 [LiteLLM Documentation](https://litellm.ai/docs)

### **Configuration Guides**
- 📖 [AWS Bedrock Configuration](./aws-bedrock-agent/default-agent-config.md)
- 📖 [Local Ollama Configuration](./local-ollama-agent/local-agent-config.md)
- 📖 [OpenAI LiteLLM Configuration](./openai-litellm-agent/openai-agent-config.md)

### **Community**
- 💬 [GitHub Discussions](https://github.com/strands-agents/samples/discussions)
- 💬 [AWS Community Forums](https://forums.aws.amazon.com/)
- 💬 [Ollama Community](https://github.com/ollama/ollama/discussions)

### **Support**
- 🆘 [GitHub Issues](https://github.com/strands-agents/samples/issues)
- 🆘 [AWS Support](https://aws.amazon.com/support/)

## 🤝 Contributing

We welcome contributions! Please see the [Contributing section](../README.md#-contributing) of the main README for details.

### **Development Setup**
```bash
git clone https://github.com/strands-agents/samples.git
cd samples/templates
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## 📄 License

This project is licensed under the Apache License 2.0 - see the [LICENSE](../LICENSE) file for details.

---

<div align="center">

**Built with ❤️ by the Strands Agents Community**

**Author:** TechStar | **Created:** 2025-11-15 | **Version:** 1.0.0

[Documentation](https://strandsagents.com) • [GitHub](https://github.com/strands-agents) • [AWS Bedrock](https://aws.amazon.com/bedrock/) • [Ollama](https://ollama.com) • [OpenAI](https://openai.com)

</div>
