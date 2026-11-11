# Lab 5: AWS Services Integration

## Technical Breakdown

This lab demonstrates how to give agents access to AWS services using the `use_aws` tool.

### The use_aws Tool

The `use_aws` tool allows agents to make AWS API calls using natural language:

```python
from strands import Agent
from strands_tools import use_aws

agent = Agent(
    system_prompt="You are an AWS S3 management assistant.",
    tools=[use_aws]
)

# Agent translates natural language to AWS API calls
response = agent("List all S3 buckets in my account")
```

### How It Works

```
User: "List all S3 buckets"
         ↓
Agent: Recognizes need for AWS API call
         ↓
Agent: Calls use_aws tool with S3 ListBuckets parameters
         ↓
use_aws: Executes boto3 API call using your AWS credentials
         ↓
Agent: Receives JSON response, formats for human reading
         ↓
User: Gets formatted bucket list
```

### Authentication Flow

The `use_aws` tool uses your existing AWS credentials:
1. Environment variables (`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`)
2. AWS credentials file (`~/.aws/credentials`)
3. IAM role (if running on AWS infrastructure)

```python
# Credentials loaded automatically via dotenv or AWS config
load_dotenv()  # Loads from .env file

agent = Agent(tools=[use_aws])  # Uses AWS credentials from environment
```

### Key Code Components

**Creating an AWS-Enabled Agent**
```python
from strands import Agent
from strands_tools import use_aws
from dotenv import load_dotenv

load_dotenv()  # Load AWS credentials from .env

system_prompt = """
You are an AWS S3 management assistant.

CAPABILITIES:
- List S3 buckets in the account
- Get bucket information and properties
- Analyze bucket contents and sizes

INSTRUCTIONS:
- Use the use_aws tool for all AWS operations
- Include security and cost considerations
"""

s3_agent = Agent(
    system_prompt=system_prompt,
    tools=[use_aws]
)
```

**Example Queries the Agent Can Handle**
```python
# These natural language queries become AWS API calls
agent("List all S3 buckets in my account")
agent("Show me details about my S3 buckets including regions")
agent("Which S3 buckets might be costing me the most money?")
agent("Are there any S3 buckets with public access?")
```

### What the Agent Does Automatically

1. **Translates natural language** → AWS API parameters
2. **Handles authentication** → Uses your AWS credentials
3. **Formats API calls** → Correct boto3 syntax
4. **Parses responses** → JSON to human-readable
5. **Handles errors** → Graceful failure messages

### Files in This Lab

| File | Purpose |
|------|---------|
| `s3_agent.py` | AWS S3 operations via natural language queries |
| `challenge_aws.py` | Fill-in-the-blank exercise for multi-service AWS agent |
| `challenge_aws_solution.py` | Complete solution for the challenge exercise |

---

## Overview
Learn to integrate Strands agents with AWS services using the use_aws tool for S3, DynamoDB, and other AWS operations.

## Learning Objectives
- Configure AWS credentials and permissions
- Use the use_aws tool for AWS service interactions
- Query S3 buckets via natural language
- Implement AWS best practices and security

## Prerequisites
- Completed Labs 1-4
- AWS account with configured credentials
- Basic understanding of AWS services

## Step-by-Step Walkthrough

### Step 1: AWS Setup
1. **Configure AWS CLI** (if not already done):
   ```bash
   aws configure
   ```

2. **Or use .env file**:
   ```bash
   # .env
   AWS_ACCESS_KEY_ID=your_key
   AWS_SECRET_ACCESS_KEY=your_secret
   AWS_DEFAULT_REGION=us-east-1
   ```

### Step 2: Run AWS S3 Agent

**What this demonstrates:** How agents translate natural language into AWS API calls using the use_aws tool. Shows cloud service integration without writing boto3 code.

**First, open and review the file:** `lab-05-aws-integration/s3_agent.py`

Study how the use_aws tool is imported and how the system prompt guides AWS operations.

**Run from the /labs root directory:**
```bash
python lab-05-aws-integration/s3_agent.py
```

**What you'll see:**
- Agent interprets your natural language query
- Calls AWS S3 APIs automatically
- Returns formatted bucket information
- No manual boto3 code required

**Try asking:**
- "List all my S3 buckets"
- "Which buckets are in us-west-2?"
- "Show me bucket details"
- "What S3 resources do I have?"

## Required IAM Permissions

For S3 operations, your IAM user/role needs:
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "s3:ListAllMyBuckets",
                "s3:GetBucketLocation",
                "s3:GetBucketPolicy",
                "s3:GetBucketAcl"
            ],
            "Resource": "*"
        }
    ]
}
```

## Key Concepts
- **AWS Authentication**: Credential management via environment or AWS config
- **IAM Permissions**: Least privilege principle - only grant needed permissions
- **Natural Language to API**: Agent translates queries to boto3 calls
- **Error Handling**: Credential and permission errors handled gracefully

**Note:** The `use_aws` tool may prompt for confirmation on operations it considers potentially sensitive. Type `y` or `yes` to proceed. This safety feature applies even to some read-only queries like listing IAM policies.

## Expected Outcomes
- Connect agents to AWS services
- Perform AWS operations via natural language
- Understand AWS security best practices
- Build cloud-integrated agents

## Step 4: Learn to Build AWS-Integrated Agents

Build an AWS-enabled agent using the Python interactive shell.

### Part A: Interactive Python Shell Practice

**Start the Python shell:**
```bash
python3
```

**Create an AWS agent:**
```python
# Import Agent and AWS tool
>>> from strands import Agent
>>> from strands_tools import use_aws

# Create AWS-enabled agent
>>> aws_agent = Agent(
...     system_prompt="You are an AWS S3 assistant.",
...     tools=[use_aws]
... )

# Test it (requires AWS credentials configured)
>>> print("Agent: ", end="")
>>> _ = aws_agent("List all S3 buckets in my account")
>>> print()

# Exit
>>> exit()
```

### Part B: Save Your AWS Agent

```bash
nano lab-05-aws-integration/my_aws_agent.py
```

**Type this:**
```python
from strands import Agent
from strands_tools import use_aws
from dotenv import load_dotenv

load_dotenv()

system_prompt = """
You are an AWS infrastructure assistant.

CAPABILITIES:
- List and describe S3 buckets
- Provide AWS resource information
- Explain AWS service configurations

INSTRUCTIONS:
- Use the use_aws tool for all AWS operations
- Provide clear, actionable information
"""

aws_agent = Agent(
    system_prompt=system_prompt,
    tools=[use_aws]
)

print("AWS Agent Ready!\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    response = aws_agent(user_input)
    print(f"\nAgent: {response}\n")
```

**Run it:**
```bash
python lab-05-aws-integration/my_aws_agent.py
```

**What You Just Learned:**
- How to integrate AWS services with agents
- How to use the use_aws tool
- How agents translate natural language to AWS API calls
- AWS security and credential management

---

## 🏆 Challenge Exercise

**Objective**: Create a multi-service AWS infrastructure agent

**Skills Tested**:
- Using the use_aws tool for AWS API calls
- Writing system prompts for AWS operations
- Handling AWS service responses
- Understanding AWS service integration patterns

**Instructions**:
1. Open `lab-05-aws-integration/challenge_aws.py` in your editor
2. Design a system prompt for multiple AWS services
3. Replace all `_____` blanks with correct code
4. Save the file
5. Run to test AWS queries:
   ```bash
   python lab-05-aws-integration/challenge_aws.py
   ```
6. Compare with `s3_agent.py` if stuck

## Next Steps
Proceed to Lab 6 to learn about agent-to-agent communication.
