# 🤖 Strands-Agents

> **Complete learning path and production templates for building AI agents with multiple model providers**

[![Strands Agents](https://img.shields.io/badge/Strands-Agents-blue)](https://strandsagents.com)
[![AWS Bedrock](https://img.shields.io/badge/AWS-Bedrock-orange)](https://aws.amazon.com/bedrock/)
[![Python](https://img.shields.io/badge/Python-3.10+-green)](https://python.org)

## 📋 Overview

This repository provides everything you need to master Strands Agents - from beginner-friendly labs to production-ready templates. Perfect for developers, enterprises, and organizations building AI agent solutions.

## 🧭 Architecture

![Strands Agents Labs architecture: what the 18 labs build](Docs/architecture.png)

The labs build outward from one idea: a **Strands Agent** is a model, a system prompt, and a set of tools, driven by an agent loop you can hook into. Labs 1-2 and 13 teach that loop. Lab 3 and the templates swap the **model provider** (Amazon Bedrock is the default path, solid green; Anthropic's API, OpenAI and others via LiteLLM, and local Ollama are the alternatives, dashed). Labs 4, 5, 10, and 14 add **tools**: your own `@tool` functions, `use_aws` against S3 and DynamoDB, MCP servers, and sandboxed shell execution. Lab 6 turns one agent into **many** with native Graph, Swarm, and the A2A protocol. The blue control-plane edges are the production concerns: Interventions and Cedar authorization guard the agent (Labs 11, 15), sessions and memory persist it (Labs 9, 16), OpenTelemetry traces observe it (Lab 7), and those traces feed the Strands Evals SDK for trajectory evaluation, red teaming, and chaos testing (Lab 18). The TypeScript seed lab is a parallel track on the same SDK ideas.

The diagram is rendered from [`Docs/render_architecture.py`](Docs/render_architecture.py) (`pip install diagrams` plus Graphviz) so it stays reproducible as the labs evolve.

**Status:** these are teaching labs and starter templates, not a production service. Every lab that calls a model was smoke-run from a fresh clone against Amazon Bedrock on `strands-agents` 1.64 (Python 3.13 and 3.14); [MAINTAINERS.md](MAINTAINERS.md) lists exactly which files ran, what was not exercised, and the re-check procedure, because the SDK ships weekly and drifts. Taking a template to production still means adding your own authentication, secrets management, deployment pipeline, and monitoring; the Lab 8 and Lab 11 material shows where those hooks go.

## 🎓 Learning Path

### **New to Strands Agents? Start Here!**

> **2026 update:** the lab path has grown from 12 to 18 labs. Labs 1-12
> cover the fundamentals (updated for the current SDK); Labs 13-18 are
> new, covering Hooks/Interrupts, Sandboxed Execution, Plugins &
> Interventions, Sessions & Snapshots, Bidirectional Streaming (voice),
> and a Strands Evals SDK deep dive. See [labs/LAB_OVERVIEW.md](./labs/LAB_OVERVIEW.md)
> for the full breakdown.

| Resource | Description | Time | Audience |
|----------|-------------|------|----------|
| 📚 [**Lab Exercises**](./labs/) | 18 hands-on labs from basics to the latest SDK capabilities | 16-20 hours | Beginners to Advanced |
| 📖 [**Complete Guide**](./Docs/Strands_Agents_Complete_Guide.md) | Comprehensive documentation | Reference | All levels |
| 🎯 [**Templates**](./templates/) | Production-ready agent templates | 5 min setup | Experienced users |

## 🚀 Quick Start Options

### **🎓 Learning Track (Recommended for New Users)**
```bash
# Clone repository
git clone https://github.com/Tech-Star1/Strands-Agents-Labs.git
cd Strands-Agents-Labs/labs

# Setup ONE virtual environment for all labs
python3 -m venv strands-venv
source strands-venv/bin/activate  # Windows: strands-venv\Scripts\activate

# Install all dependencies once
pip install -r requirements.txt

# Run Lab 1 from labs root directory
python lab-01-getting-started/basic_agent.py
```

### **🎯 Production Track (Experienced Users)**

| Template | Use Case | Setup Time | Privacy Level |
|----------|----------|------------|---------------|
| [**AWS Bedrock**](./templates/aws-bedrock-agent/) | Enterprise/Government | 5 min | AWS Secure |
| [**Local Ollama**](./templates/local-ollama-agent/) | Privacy-First | 10 min | 100% Local |
| [**OpenAI LiteLLM**](./templates/openai-litellm-agent/) | Multi-Provider | 5 min | Provider Dependent |

### **1-Minute Setup**
```bash
# Clone repository
git clone https://github.com/Tech-Star1/Strands-Agents-Labs.git
cd Strands-Agents-Labs

# Choose your template
cd templates/aws-bedrock-agent  # or local-ollama-agent, openai-litellm-agent

# Copy and customize
cp default-agent.py my-assistant.py

# Install dependencies
pip install strands-agents strands-agents-tools

# Configure (see template README)
# Run
python my-assistant.py
```

## 📁 Repository Structure

### **🎓 Labs** (`labs/`)
18 comprehensive lab exercises with hands-on learning:

**Each lab includes:**
- Pre-built examples to run and explore
- Interactive Python shell exercises to build from scratch (Labs 1-12)
- Step-by-step walkthroughs with explanations
- Challenge exercises to test your knowledge (Labs 1-12)

**Lab Topics:**
- **Lab 1**: Getting Started - Installation and basic setup
- **Lab 2**: Creating Agents - System prompts and specialization
- **Lab 3**: Model Providers - AWS, Anthropic, OpenAI, Ollama
- **Lab 4**: Tool Integration - HTTP, custom tools, MCP servers
- **Lab 5**: AWS Integration - S3, DynamoDB, cloud services
- **Lab 6**: Agent Communication - native Graph, Swarm, and A2A protocol
- **Lab 7**: Observability - native OpenTelemetry + the Strands Evals SDK (plus Langfuse/Ragas)
- **Lab 8**: Best Practices - Production deployment and security
- **Lab 9**: Memory & Persistence - mem0 and native `strands.memory`
- **Lab 10**: MCP Integration - External data via Model Context Protocol
- **Lab 11**: Guardrails & Safety - Input validation, PII protection, and the native Interventions framework
- **Lab 12**: Web UI - Building interfaces with Streamlit, sync and async streaming
- **Lab 13** *(new)*: Hooks & Interrupts - Fine-grained control over the agent loop
- **Lab 14** *(new)*: Sandboxed Execution - Safe shell/code execution via Docker/SSH sandboxes
- **Lab 15** *(new)*: Plugins & Interventions - Skills, Steering, and Cedar-based authorization
- **Lab 16** *(new)*: Sessions & Snapshots - Automatic persistence and manual checkpointing
- **Lab 17** *(new)*: Bidirectional Streaming - Real-time voice/text agents
- **Lab 18** *(new)*: Strands Evals Deep Dive - Trajectory evaluation, deterministic checks, red teaming

**Setup:** One shared virtual environment in `/labs` root. All labs run from there.

### **🎯 Templates** (`templates/`)
Production-ready agent templates with complete documentation:
- **AWS Bedrock Agent** - Enterprise cloud deployment
- **Local Ollama Agent** - Privacy-first local processing  
- **OpenAI LiteLLM Agent** - Multi-provider flexibility

### **📖 Documentation** (`Docs/`)
Comprehensive guides and documentation:
- **Complete Development Guide** - In-depth technical documentation
- **Architecture guides** - System design and patterns
- **Best practices** - Security, performance, deployment

### **🔐 IAM Policies** (`iam-policies/`)
AWS IAM policies and security configurations:
- Basic user permissions for labs
- Production deployment roles
- Service-specific access policies

## 🛠️ Installation

### Prerequisites
- Python 3.10 or higher
- AWS CLI configured (for AWS Bedrock)
- Git for cloning the repository

### Lab Setup (Recommended for Learning)
```bash
# Clone and navigate to labs
git clone https://github.com/Tech-Star1/Strands-Agents-Labs.git
cd Strands-Agents-Labs/labs

# Create ONE virtual environment for all labs
python3 -m venv strands-venv
source strands-venv/bin/activate  # Windows: strands-venv\Scripts\activate

# Install all dependencies once
pip install -r requirements.txt

# Run any lab from the labs root directory
python lab-01-getting-started/basic_agent.py
python lab-02-creating-agents/ai_expert.py
# etc.
```

### Standalone Installation (For Production Use)
```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install core framework
pip install strands-agents strands-agents-tools

# For specific providers
pip install strands-agents[litellm]  # OpenAI, Azure, Anthropic
pip install strands-agents[ollama]   # Local Ollama models
```

### AWS Bedrock Setup
```bash
# Configure AWS credentials
aws configure

# Install AWS dependencies
pip install boto3
```

### Local Ollama Setup
```bash
# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Start Ollama service
ollama serve

# Pull a model
ollama pull llama3.2:1b
```

## 🎯 Use Cases

### **Enterprise & Government**
- **Compliance-Aligned AI** - builds on AWS services covered by HIPAA eligibility, FERPA, and FedRAMP programs (your workload's compliance remains your responsibility)
- **Data Sovereignty** - Keep data in your AWS account
- **Enterprise Solutions** - Customer-specific assistants
- **Audit & Governance** - Complete request logging

### **Privacy-Focused Organizations**
- **Air-Gap Compatible** - 100% local processing
- **Healthcare** - Patient data never leaves premises
- **Legal** - Confidential document analysis
- **Research** - Proprietary data protection

### **Development Teams**
- **Multi-Provider Flexibility** - OpenAI, Azure, Anthropic, Cohere
- **Cost Optimization** - Smart model routing
- **Rapid Prototyping** - Production-ready templates
- **Scalable Architecture** - From prototype to enterprise

## 🔒 Security & Compliance

### **Cloud Security (AWS Bedrock)**
- ✅ Enterprise-grade AWS security controls
- ✅ Data stays in your AWS account
- ✅ Built on services in scope for AWS compliance programs (HIPAA eligible, FERPA, FedRAMP)
- ✅ Complete audit trails

### **Local Security (Ollama)**
- ✅ 100% local processing - no data leaves your machine
- ✅ Air-gap compatible for sensitive environments
- ✅ Full control over the entire AI stack
- ✅ No external API dependencies

### **Multi-Provider Security (LiteLLM)**
- ✅ Choose providers based on security requirements
- ✅ Secure API key management
- ✅ Provider fallback for redundancy
- ✅ Built-in rate limiting and cost controls

## 📊 Performance & Cost

### **Model Comparison**

| Provider | Model | Use Case | Cost | Speed |
|----------|-------|----------|------|-------|
| **AWS Bedrock** | Claude Sonnet 4.6 | Complex reasoning | $$$ | Medium |
| **AWS Bedrock** | Claude Haiku 4.5 | Fast responses | $ | Fast |
| **Ollama** | llama3.2:1b | Local, basic tasks | Free* | Fast |
| **Ollama** | llama3.2:7b | Local, high quality | Free* | Medium |
| **OpenAI** | GPT-4o | Complex analysis | $$$ | Fast |
| **OpenAI** | GPT-4o Mini | Balanced performance | $$ | Fast |

*Free after initial model download

## 🚀 Deployment Options

### **Development**
```bash
# Direct execution
python agent.py

# Single query mode  
python agent.py "Your question here"

# Module import
from agent import create_agent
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
    return {'statusCode': 200, 'body': str(response)}
```

#### **Kubernetes**
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: strands-agent
spec:
  replicas: 3
  template:
    spec:
      containers:
      - name: agent
        image: my-strands-agent:latest
```

## 📚 Documentation

- 📖 **[Lab Exercises](./labs/)** - Complete 18-lab learning path
- 📖 **[Complete Development Guide](./Docs/Strands_Agents_Complete_Guide.md)** - Comprehensive technical documentation
- 📖 **[Templates Guide](./templates/README.md)** - Production template documentation
- 📖 **[IAM Policies](./iam-policies/README.md)** - AWS security configurations
- 📖 **[Strands Agent Use Cases (Advanced RAG Lab 4)](https://github.com/aws-samples/sample-advanced-rag-using-bedrock-and-sagemaker/tree/main/Lab%204.%20Strands%20Agent)** - AWS sample use cases
- 📖 **[Strands Framework](https://strandsagents.com)** - Official framework docs
- 📖 **[AWS Bedrock](https://docs.aws.amazon.com/bedrock/)** - AWS Bedrock documentation
- 📖 **[Ollama](https://ollama.com/docs)** - Local model deployment

## 🧭 Maintainers

Before running a workshop or assuming the labs are fully current, read
[MAINTAINERS.md](MAINTAINERS.md). It records the exact SDK versions the labs
were last run against, which files were exercised live, the pre-workshop
smoke-test checklist, and deliberately out-of-scope follow-ups (such as
expanding the TypeScript seed into a full track).

## 🤝 Contributing

We welcome contributions! Here's how to get started:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Make your changes** and test thoroughly
4. **Commit your changes**: `git commit -m 'Add amazing feature'`
5. **Push to the branch**: `git push origin feature/amazing-feature`
6. **Submit a pull request**

### **Development Setup**
```bash
git clone https://github.com/Tech-Star1/Strands-Agents-Labs.git
cd Strands-Agents-Labs
python -m venv venv
source venv/bin/activate
pip install -r labs/requirements.txt
```

## 📄 License

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

## 🟦 TypeScript Track (seed)

The 18-lab learning path is Python. A **seed** TypeScript track lives in
[`ts-labs/`](ts-labs/) — one fully-working, type-checked quickstart lab on
the stable `@strands-agents/sdk`, as a template for building out a full TS
track. See [ts-labs/README.md](ts-labs/README.md).

## 🆘 Support

- 🐛 **Issues**: [GitHub Issues](https://github.com/Tech-Star1/Strands-Agents-Labs/issues)
- 💬 **Discussions**: [GitHub Discussions](https://github.com/Tech-Star1/Strands-Agents-Labs/discussions)
- 📧 **Contact**: [warner.bell21@gmail.com](mailto:warner.bell21@gmail.com)

---

<div align="center">

**Built with ❤️ for the AI Agent Community**

**Author:** Warner Bell (Tech-Star1) | **Created:** 2025-11-15

[🌟 Star this repo](https://github.com/Tech-Star1/Strands-Agents-Labs) • [🐛 Report Bug](https://github.com/Tech-Star1/Strands-Agents-Labs/issues) • [💡 Request Feature](https://github.com/Tech-Star1/Strands-Agents-Labs/issues)

</div>
