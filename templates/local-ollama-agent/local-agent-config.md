# 🏠 Local Agent Configuration Guide

> **Comprehensive customization guide for the `local-agent.py` template using Ollama**

[![Strands Agents](https://img.shields.io/badge/Strands-Agents-blue)](https://strandsagents.com)
[![Ollama](https://img.shields.io/badge/Ollama-Local-green)](https://ollama.com)
[![Privacy First](https://img.shields.io/badge/Privacy-First-red)](./local-agent-config.md)

## 📋 Table of Contents

- [🚀 Quick Configuration](#-quick-configuration)
- [📦 Requirements & Installation](#-requirements--installation)
- [🏠 Ollama Setup & Installation](#-ollama-setup--installation)
- [📝 System Prompts by Use Case](#-system-prompts-by-use-case)
- [🛠️ Tool Configuration](#️-tool-configuration)
- [🔒 Privacy & Security](#-privacy--security)
- [📊 Performance Tuning](#-performance-tuning)
- [🚀 Deployment Options](#-deployment-options)
- [💡 Advanced Customization](#-advanced-customization)
- [📚 Best Practices](#-best-practices)

## 🚀 Quick Configuration

### **5-Minute Local Setup**

1. **Copy template:**
   ```bash
   cp local-agent.py my-private-assistant.py
   ```

2. **Install requirements:**
   ```bash
   pip install strands-agents strands-agents-tools strands-agents[ollama] requests
   ```

3. **Install and setup Ollama:**
   ```bash
   curl -fsSL https://ollama.com/install.sh | sh
   ollama serve
   ollama pull llama3.2:1b
   ```

4. **Edit key variables:**
   ```python
   AGENT_NAME = "PrivateAssistant"
   MODEL_ID = "llama3.2:1b"  # or "llama3.2:3b", "mistral:7b"
   SYSTEM_PROMPT = """Your custom privacy-focused prompt here..."""
   ```

5. **Run:**
   ```bash
   python my-private-assistant.py
   ```

## 📦 Requirements & Installation

### **Core Requirements**

```bash
# Basic Strands Agents
pip install strands-agents>=1.16.0

# Tools package
pip install strands-agents-tools>=0.2.15

# Ollama integration
pip install strands-agents[ollama]

# HTTP requests for tools
pip install requests>=2.28.0
```

### **Installation Commands**

#### **All-in-One Installation**
```bash
pip install strands-agents[ollama] strands-agents-tools requests
```

#### **From Requirements File**
Create `requirements.txt`:
```txt
strands-agents[ollama]>=1.16.0
strands-agents-tools>=0.2.15
requests>=2.28.0
```

Install:
```bash
pip install -r requirements.txt
```

### **Ollama Prerequisites**

#### **System Requirements**
| Component | Minimum | Recommended |
|-----------|---------|-------------|
| **RAM** | 4GB | 16GB+ |
| **Storage** | 10GB free | 50GB+ |
| **CPU** | 2 cores | 4+ cores |
| **GPU** | None (CPU only) | NVIDIA GPU (optional) |

#### **Ollama Installation**
```bash
# Linux/macOS (recommended)
curl -fsSL https://ollama.com/install.sh | sh

# Windows - Download from https://ollama.com/download/windows

# Docker (alternative)
docker run -d -v ollama:/root/.ollama -p 11434:11434 --name ollama ollama/ollama
```

### **Dependency Details**

| Package | Version | Purpose |
|---------|---------|---------|
| `strands-agents[ollama]` | >=1.16.0 | Core framework with Ollama support |
| `strands-agents-tools` | >=0.2.15 | Pre-built tools and utilities |
| `requests` | >=2.28.0 | HTTP requests for status checks |
| `ollama` | Latest | Local model server (separate install) |

## 🏠 Ollama Setup & Installation

### **Model Management**

#### **Download Models**
```bash
# Small, fast model (1B parameters)
ollama pull llama3.2:1b

# Balanced model (3B parameters)
ollama pull llama3.2:3b

# High-quality model (7B parameters)
ollama pull llama3.2:7b

# Code-focused model
ollama pull mistral:7b

# List downloaded models
ollama list
```

#### **Model Comparison**

| Model | Size | RAM Required | Speed | Quality | Best For |
|-------|------|--------------|-------|---------|----------|
| **llama3.2:1b** | 1.3GB | 4GB+ | Very Fast | Good | Quick responses, basic tasks |
| **llama3.2:3b** | 2.0GB | 8GB+ | Fast | Better | Balanced performance |
| **llama3.2:7b** | 4.1GB | 16GB+ | Medium | High | Complex reasoning |
| **mistral:7b** | 4.1GB | 16GB+ | Medium | High | Code generation, analysis |

## 📝 System Prompts by Use Case

### 🔒 **Privacy-First Assistant**

```python
SYSTEM_PROMPT = """You are a privacy-first AI assistant that processes all data locally on this machine.

🎯 **Core Principles:**
- All processing happens locally - no data ever leaves this machine
- Never suggest sending data to external services or APIs
- Prioritize local file processing and analysis
- Maintain complete user privacy and data sovereignty
- Be transparent about your local-only capabilities

Focus on empowering users with local, private AI assistance while maintaining the highest standards of data privacy."""
```

### 💻 **Development Assistant**

```python
SYSTEM_PROMPT = """You are a local coding assistant helping with software development tasks.

🎯 **Your Expertise:**
- Code analysis, review, and optimization
- Debugging and troubleshooting assistance
- Architecture and design pattern guidance
- Local development environment setup

🎯 **Privacy & Security:**
- All code analysis happens locally
- No code is sent to external services
- Protect proprietary and sensitive code

Provide expert-level coding assistance while keeping all code and intellectual property completely private and secure."""
```

## 🛠️ Tool Configuration

### **File Operations Settings**

```python
# Security configuration for file operations
ALLOWED_EXTENSIONS = ['.txt', '.md', '.py', '.js', '.json', '.csv', '.log']
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB limit
RESTRICTED_PATHS = ['/etc/', '/sys/', '/proc/', '/usr/', '/bin/']
```

## 🔒 Privacy & Security

### **Local Processing Benefits**

| Aspect | Local Processing | Cloud Processing |
|--------|------------------|------------------|
| **Data Privacy** | 100% Private | Depends on provider |
| **Internet Required** | No (after setup) | Yes |
| **Data Sovereignty** | Complete control | Provider dependent |
| **Compliance** | Air-gap compatible | Provider compliance |

## 📊 Performance Tuning

### **Model Performance Settings**

```python
# Performance-optimized model parameters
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
    }
}
```

## 🚀 Deployment Options

### **Standalone Deployment**

#### **Direct Execution**
```bash
# Simple execution
python local-agent.py

# With custom configuration
MODEL_ID=llama3.2:3b python local-agent.py
```

## 💡 Advanced Customization

### **Custom Model Integration**

```python
# Add support for custom models
CUSTOM_MODELS = {
    'coding': {
        'model_id': 'codellama:7b',
        'params': {
            'temperature': 0.2,  # Lower for more precise code
            'max_tokens': 2000,
        }
    }
}
```

## 📚 Best Practices

### **Development Best Practices**

1. **Model Management**
   - Start with smaller models for development
   - Use larger models only when needed
   - Monitor resource usage regularly

2. **Security**
   - Validate all file paths
   - Implement input sanitization
   - Use secure temporary files

3. **Performance**
   - Profile your application regularly
   - Optimize model parameters for your use case
   - Monitor memory usage

---

**Last Updated:** 2025-11-15  
**Version:** 1.0.0  
**Author:** TechStar
