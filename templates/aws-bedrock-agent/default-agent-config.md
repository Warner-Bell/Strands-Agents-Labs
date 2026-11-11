# 🔧 AWS Bedrock Agent Configuration Guide

> **Comprehensive customization guide for the `default-agent.py` template**

[![Strands Agents](https://img.shields.io/badge/Strands-Agents-blue)](https://strandsagents.com)
[![AWS Bedrock](https://img.shields.io/badge/AWS-Bedrock-orange)](https://aws.amazon.com/bedrock/)
[![Configuration](https://img.shields.io/badge/Config-Guide-green)](./default-agent-config.md)

## 📋 Table of Contents

- [🚀 Quick Configuration](#-quick-configuration)
- [📦 Requirements & Installation](#-requirements--installation)
- [🤖 Model Provider Setup](#-model-provider-setup)
- [📝 System Prompts by Use Case](#-system-prompts-by-use-case)
- [🛠️ Tool Configuration](#️-tool-configuration)
- [🔒 Security & Compliance](#-security--compliance)
- [📊 Performance Tuning](#-performance-tuning)
- [🚀 Deployment Options](#-deployment-options)
- [💡 Advanced Customization](#-advanced-customization)
- [📚 Best Practices](#-best-practices)

## 🚀 Quick Configuration

### **5-Minute Setup**

1. **Copy template:**
   ```bash
   cp default-agent.py my-tam-assistant.py
   ```

2. **Install requirements:**
   ```bash
   pip install strands-agents strands-agents-tools ddgs boto3
   ```

3. **Configure AWS:**
   ```bash
   aws configure
   ```

4. **Edit these key variables:**
   ```python
   AGENT_NAME = "TAMAssistant"
   SYSTEM_PROMPT = """Your custom prompt here..."""
   DEFAULT_SEARCH_REGION = "us-en"
   LOG_LEVEL = logging.INFO
   ```

5. **Run:**
   ```bash
   python my-tam-assistant.py
   ```

## 📦 Requirements & Installation

### **Core Requirements**

```bash
# Basic Strands Agents
pip install strands-agents>=1.16.0

# Tools package
pip install strands-agents-tools>=0.2.15

# Web search capability
pip install ddgs>=9.9.1

# AWS SDK
pip install boto3>=1.40.0

# HTTP requests
pip install requests>=2.28.0
```

### **Installation Commands**

#### **All-in-One Installation**
```bash
pip install strands-agents strands-agents-tools ddgs boto3 requests
```

#### **From Requirements File**
Create `requirements.txt`:
```txt
strands-agents>=1.16.0
strands-agents-tools>=0.2.15
ddgs>=9.9.1
boto3>=1.40.0
requests>=2.28.0
```

Install:
```bash
pip install -r requirements.txt
```

#### **Virtual Environment Setup**
```bash
# Create virtual environment
python -m venv bedrock-agent-env

# Activate (Linux/macOS)
source bedrock-agent-env/bin/activate

# Activate (Windows)
bedrock-agent-env\Scripts\activate

# Install requirements
pip install strands-agents strands-agents-tools ddgs boto3
```

### **AWS Prerequisites**

#### **AWS CLI Configuration**
```bash
# Install AWS CLI
pip install awscli

# Configure credentials
aws configure
# AWS Access Key ID: [Your Access Key]
# AWS Secret Access Key: [Your Secret Key]
# Default region name: us-east-1
# Default output format: json
```

#### **Required AWS Permissions**
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "bedrock:InvokeModel",
                "bedrock:InvokeModelWithResponseStream",
                "bedrock:GetFoundationModel",
                "bedrock:ListFoundationModels"
            ],
            "Resource": "*"
        }
    ]
}
```

### **Dependency Details**

| Package | Version | Purpose |
|---------|---------|---------|
| `strands-agents` | >=1.16.0 | Core framework with AWS Bedrock support |
| `strands-agents-tools` | >=0.2.15 | Pre-built tools and utilities |
| `ddgs` | >=9.9.1 | DuckDuckGo search integration |
| `boto3` | >=1.40.0 | AWS SDK for Python |
| `requests` | >=2.28.0 | HTTP requests for web tools |

## 🤖 Model Provider Setup

### **AWS Bedrock Configuration**

#### **Basic Setup (Recommended)**
```python
# Uses your AWS credentials and default region
agent = Agent(
    system_prompt=SYSTEM_PROMPT,
    tools=available_tools,
    # Automatically uses Claude 3.7 Sonnet
)
```

#### **Advanced Configuration**
```python
agent = Agent(
    system_prompt=SYSTEM_PROMPT,
    tools=available_tools,
    model="global.anthropic.claude-sonnet-4-6",  # Specific model
    region="us-east-1",                                  # Specific region
    temperature=0.7,                                     # Creativity (0.0-1.0)
    max_tokens=4000,                                     # Response length
)
```

### **Available Models**

| Model | Model ID | Best For | Cost | Speed |
|-------|----------|----------|------|-------|
| **Claude Sonnet 4.6** | `global.anthropic.claude-sonnet-4-6` | Complex reasoning, coding, analysis | $$$ | Medium |
| **Claude Haiku 4.5** | `us.anthropic.claude-haiku-4-5-20251001-v1:0` | Fast responses, simple tasks | $ | Fast |
| **Llama 3.2 90B** | `meta.llama3-2-90b-instruct-v1:0` | Open source, general purpose | $$ | Medium |
| **Llama 3.2 11B** | `meta.llama3-2-11b-instruct-v1:0` | Lightweight, cost-effective | $ | Fast |

### **AWS Regions**

| Region | Code | Location | Latency |
|--------|------|----------|---------|
| **US East (N. Virginia)** | `us-east-1` | Default, lowest cost | Lowest (East Coast) |
| **US West (Oregon)** | `us-west-2` | West Coast | Low (West Coast) |
| **Europe (Ireland)** | `eu-west-1` | European users | Medium (Europe) |
| **Asia Pacific (Sydney)** | `ap-southeast-2` | APAC users | Medium (APAC) |

## 📝 System Prompts by Use Case

### 🔧 **Technical Account Manager**

```python
SYSTEM_PROMPT = """You are a Senior Technical Account Manager assistant specializing in AWS architecture and customer success.

🎯 **Your Expertise:**
- AWS Well-Architected Framework (all 6 pillars)
- Cost optimization and FinOps strategies
- Security best practices and compliance frameworks
- Performance optimization and monitoring
- Disaster recovery and business continuity planning
- Migration strategies and modernization approaches

🎯 **Your Approach:**
- Always provide actionable, specific recommendations
- Reference relevant AWS documentation and best practices
- Consider cost, security, and operational impact in all advice
- Ask clarifying questions to understand customer context
- Provide implementation timelines and resource estimates

Focus on helping customers achieve operational excellence while optimizing costs and maintaining the highest security standards."""
```

### 🏛️ **Government Technology Advisor**

```python
SYSTEM_PROMPT = """You are a Government Technology Advisor specializing in digital transformation and AWS solutions for public sector organizations.

🎯 **Your Expertise:**
- Compliance frameworks: NIST, FERPA, HIPAA, FedRAMP, FISMA
- Government cloud security requirements and best practices
- Citizen service modernization and digital transformation
- Public sector budget optimization and procurement processes
- Data sovereignty, privacy, and transparency requirements

🎯 **Your Approach:**
- Always prioritize compliance and regulatory requirements
- Consider public sector budget constraints and approval processes
- Focus on citizen outcomes and service improvement
- Ensure transparency and accountability in recommendations

Provide practical guidance that balances innovation with compliance, fiscal responsibility, and public service excellence."""
```

## 🛠️ Tool Configuration

### **Web Search Tool Settings**

```python
# Basic Configuration
DEFAULT_SEARCH_REGION = "us-en"     # Search locale
DEFAULT_MAX_RESULTS = 5             # Results per search
SEARCH_TIMEOUT = 30                 # Timeout in seconds
```

### **Available Search Regions**

| Region Code | Language/Location | Best For |
|-------------|-------------------|----------|
| `us-en` | United States English | US-focused content |
| `uk-en` | United Kingdom English | UK/European content |
| `ca-en` | Canadian English | Canadian content |
| `au-en` | Australian English | APAC content |

## 🔒 Security & Compliance

### **AWS Bedrock Benefits**

| Aspect | AWS Bedrock | Other Providers |
|--------|-------------|-----------------|
| **Data Privacy** | AWS Secure | Varies by provider |
| **Compliance** | HIPAA, FERPA, FedRAMP ready | Provider dependent |
| **Data Sovereignty** | Your AWS account | Provider servers |
| **Audit Trail** | CloudTrail integration | Limited |

### **Security Best Practices**

#### **IAM Configuration**
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "bedrock:InvokeModel"
            ],
            "Resource": "arn:aws:bedrock:*:*:foundation-model/anthropic.claude-*"
        }
    ]
}
```

## 📊 Performance Tuning

### **Cost Optimization**

```python
# Model selection by use case
COST_OPTIMIZED_MODELS = {
    'simple_queries': 'us.anthropic.claude-haiku-4-5-20251001-v1:0',
    'standard_tasks': 'global.anthropic.claude-sonnet-4-6',
    'complex_analysis': 'global.anthropic.claude-sonnet-4-6'
}
```

## 🚀 Deployment Options

### **Local Development**
```bash
# Direct execution
python default-agent.py

# With specific AWS profile
AWS_PROFILE=my-profile python default-agent.py
```

### **AWS Lambda Deployment**
```python
import json
from default_agent import create_agent

def lambda_handler(event, context):
    agent = create_agent()
    query = event.get('query', '')
    response = agent(query)
    return {
        'statusCode': 200,
        'body': json.dumps({'response': response})
    }
```

## 💡 Advanced Customization

### **Multi-Region Deployment**
```python
def create_multi_region_agent(preferred_regions: list) -> Agent:
    """Create agent with multi-region fallback."""
    for region in preferred_regions:
        try:
            agent = Agent(
                system_prompt=SYSTEM_PROMPT,
                tools=available_tools,
                region=region
            )
            return agent
        except Exception as e:
            print(f"Failed to initialize in {region}: {e}")
            continue
    raise Exception("No available regions")
```

## 📚 Best Practices

### **Development Best Practices**

1. **AWS Configuration**
   - Use IAM roles instead of access keys when possible
   - Implement least-privilege access policies
   - Enable CloudTrail for audit logging

2. **Cost Management**
   - Monitor usage with CloudWatch
   - Set up billing alerts
   - Use appropriate model for task complexity

3. **Security**
   - Never log sensitive data
   - Use VPC endpoints for enhanced security
   - Implement proper error handling

---

**Last Updated:** 2025-11-15  
**Version:** 1.0.0  
**Author:** TechStar
