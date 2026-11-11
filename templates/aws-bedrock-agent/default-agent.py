#!/usr/bin/env python3
"""
AWS Bedrock Agent Template - Default Configuration
=================================================

A robust, customizable template for creating Strands agents with AWS Bedrock
and web search capabilities. Perfect for TAM use cases and government applications.

Author: TechStar
Created: 2025-11-15
"""

import ast
import logging
import operator
import sys
from typing import Optional

from ddgs import DDGS
from ddgs.exceptions import DDGSException, RatelimitException
from strands import Agent, tool

# =============================================================================
# CONFIGURATION SECTION - CUSTOMIZE THESE VALUES
# =============================================================================

# Logging Configuration
# Options: DEBUG, INFO, WARNING, ERROR, CRITICAL
LOG_LEVEL = logging.INFO

# Agent Configuration
AGENT_NAME = "DefaultAgent"  # Customize: "GovTechAssistant", "TAMHelper", "CitizenServices"

# System Prompt - CUSTOMIZE THIS FOR YOUR USE CASE
SYSTEM_PROMPT = """You are a helpful AI assistant powered by AWS Bedrock.
You can search the web for current information and provide detailed, accurate responses.
Always be professional, helpful, and provide well-structured answers.

CUSTOMIZE THIS PROMPT FOR YOUR SPECIFIC USE CASE:
- For TAM: "You are a Technical Account Manager assistant specializing in AWS architecture..."
- For GovTech: "You are a government technology advisor helping with digital transformation..."
- For Education: "You are an educational technology consultant helping schools with AWS solutions..."
- For Healthcare: "You are a healthcare IT consultant specializing in HIPAA-compliant AWS solutions..."
"""

# Web Search Configuration
DEFAULT_SEARCH_REGION = "us-en"  # Options: "us-en", "uk-en", "ca-en", "au-en", etc.
DEFAULT_MAX_RESULTS = 5          # Customize: 3-10 results per search
SEARCH_TIMEOUT = 30              # Seconds before search timeout

# AWS Bedrock Configuration (automatically uses your AWS credentials)
# Model will default to Claude 3.7 Sonnet in your configured AWS region
# To customize model, uncomment and modify the Agent initialization below

# Interactive Mode Configuration
WELCOME_MESSAGE = f"""
🤖 {AGENT_NAME}: Hello! I'm your AI assistant.
I can help you with questions and search the web for current information.
Type 'exit', 'quit', or 'bye' to end our conversation.
"""

EXIT_MESSAGE = "Thank you for using the assistant! 👋"

# =============================================================================
# TOOL DEFINITIONS
# =============================================================================

@tool
def websearch(
    keywords: str, 
    region: str = DEFAULT_SEARCH_REGION, 
    max_results: Optional[int] = DEFAULT_MAX_RESULTS
) -> str:
    """
    Search the web for current information using DuckDuckGo.
    
    This tool provides real-time web search capabilities for the agent.
    Perfect for finding current information, news, documentation, or research.
    
    Args:
        keywords (str): The search query keywords
            Examples: "AWS Lambda best practices", "NIST cybersecurity framework", 
                     "government cloud migration strategies"
        region (str): Search region for localized results
            Options: "us-en" (US English), "uk-en" (UK English), "ca-en" (Canadian English)
        max_results (int): Maximum number of search results to return
            Range: 1-10 (recommended: 3-5 for focused results)
    
    Returns:
        str: Formatted search results or error message
    """
    try:
        # Validate inputs
        if not keywords or not keywords.strip():
            return "Error: Search keywords cannot be empty."
        
        if max_results and (max_results < 1 or max_results > 10):
            max_results = DEFAULT_MAX_RESULTS
        
        # Perform search
        results = DDGS().text(
            keywords.strip(), 
            region=region, 
            max_results=max_results
        )
        
        if not results:
            return f"No search results found for: {keywords}"
        
        return results
        
    except RatelimitException:
        return "Search rate limit exceeded. Please try again in a moment."
    except DDGSException as e:
        return f"Search service error: {str(e)}"
    except Exception as e:
        return f"Unexpected search error: {str(e)}"

# Security note (fixed 2026 update): the original version of this tool used
# eval() to compute results, which is unsafe even with a character allow-list
# (e.g. "()" alone can be abused, and eval() executes arbitrary Python syntax,
# not just arithmetic). This version walks a parsed AST and only permits a
# fixed set of numeric operators, so no arbitrary code can ever execute.
# For production agents, prefer the vetted `strands_tools.calculator` tool
# from the strands-agents-tools package instead of a hand-rolled one.
_ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
    ast.Mod: operator.mod,
}


def _safe_eval(node: ast.AST) -> float:
    """Recursively evaluate a parsed arithmetic AST, rejecting anything
    that isn't a number or an allowed operator (no names, calls, attributes,
    subscripts, comprehensions, etc.)."""
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_OPERATORS:
        return _ALLOWED_OPERATORS[type(node.op)](_safe_eval(node.left), _safe_eval(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_OPERATORS:
        return _ALLOWED_OPERATORS[type(node.op)](_safe_eval(node.operand))
    raise ValueError("Expression contains disallowed syntax")


@tool
def calculator(expression: str) -> str:
    """
    Perform basic mathematical calculations.
    
    Args:
        expression (str): Mathematical expression to evaluate
            Examples: "2 + 2", "10 * 5", "100 / 4", "(5 + 3) * 2"
    
    Returns:
        str: Calculation result or error message
    """
    try:
        parsed = ast.parse(expression, mode="eval")
        result = _safe_eval(parsed.body)
        return f"{expression} = {result}"
    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."
    except (SyntaxError, ValueError):
        return "Error: Only basic math operations (+ - * / ** %) are allowed."
    except Exception as e:
        return f"Error calculating '{expression}': {str(e)}"

# ADD MORE CUSTOM TOOLS HERE:
# @tool
# def your_custom_tool(param: str) -> str:
#     """Your custom tool description."""
#     # Your implementation here
#     return "Result"

# =============================================================================
# AGENT INITIALIZATION
# =============================================================================

def create_agent() -> Agent:
    """
    Create and configure the Strands agent.
    
    Returns:
        Agent: Configured Strands agent instance
    """
    # Configure logging
    logging.getLogger("strands").setLevel(LOG_LEVEL)
    
    # Define available tools
    available_tools = [
        websearch,
        calculator,
        # Add your custom tools here
    ]
    
    # Create agent with default Bedrock configuration
    agent = Agent(
        system_prompt=SYSTEM_PROMPT,
        tools=available_tools,
        # Uncomment and customize these for advanced configuration.
        # As of the 2026 SDK, model configuration goes through BedrockModel
        # rather than plain kwargs on Agent:
        #
        # from strands.models import BedrockModel
        # model = BedrockModel(
        #     model_id="global.anthropic.claude-sonnet-4-6",  # current Bedrock model ID
        #     region_name="us-east-1",
        #     temperature=0.7,
        #     max_tokens=4000,
        #     service_tier="priority",  # "default" | "priority" | "flex" - trade latency for cost
        # )
        # agent = Agent(system_prompt=SYSTEM_PROMPT, tools=available_tools, model=model)
    )
    
    return agent

# =============================================================================
# DEPLOYING THIS TEMPLATE
# =============================================================================
#
# The flagship deployment target for Bedrock-backed Strands agents is Amazon
# Bedrock AgentCore Runtime: a serverless, session-isolated platform that
# scales agents without managing servers. See:
# https://strandsagents.com/docs/user-guide/deploy/deploy_to_bedrock_agentcore/
#
# Minimal AgentCore-ready wrapper (add to a separate `agentcore_app.py`):
#
#   from bedrock_agentcore.runtime import BedrockAgentCoreApp
#   from default_agent import create_agent
#
#   app = BedrockAgentCoreApp()
#   agent = create_agent()
#
#   @app.entrypoint
#   def invoke(payload: dict) -> str:
#       return agent(payload.get("prompt", ""))
#
#   if __name__ == "__main__":
#       app.run()
#
# Then deploy with the AgentCore starter toolkit:
#   pip install bedrock-agentcore bedrock-agentcore-starter-toolkit
#   agentcore configure -e agentcore_app.py
#   agentcore launch
#
# Other supported deploy targets (see templates/README.md and Lab 14):
# AWS Lambda, Fargate, App Runner, EKS, EC2 (all via CDK), Docker, Kubernetes,
# and Terraform.

# =============================================================================
# INTERACTIVE MODE FUNCTIONS
# =============================================================================

# ANSI color codes for terminal output
class Colors:
    CYAN = '\033[96m'       # User query color
    GREEN = '\033[92m'      # Agent response color
    YELLOW = '\033[93m'     # Warning/info color
    RED = '\033[91m'        # Error color
    BOLD = '\033[1m'        # Bold text
    RESET = '\033[0m'       # Reset to default

def get_user_input(prompt: str) -> str:
    """Get user input with proper error handling."""
    try:
        user_input = input(prompt).strip()
        return user_input
    except (EOFError, KeyboardInterrupt):
        print(f"\n{Colors.YELLOW}{EXIT_MESSAGE}{Colors.RESET}")
        sys.exit(0)
    except Exception as e:
        print(f"{Colors.RED}Input error: {e}{Colors.RESET}")
        return ""

def run_interactive_mode(agent: Agent) -> None:
    """
    Run the agent in interactive mode.
    
    Args:
        agent (Agent): The configured Strands agent
    """
    print(WELCOME_MESSAGE)
    
    try:
        while True:
            # Get user input
            user_input = get_user_input(f"\n{Colors.CYAN}{Colors.BOLD}You > {Colors.RESET}")
            
            # Handle empty input
            if not user_input:
                print("Please enter a question or type 'exit' to quit.")
                continue
            
            # Handle exit commands
            if user_input.lower() in ['exit', 'quit', 'bye', 'goodbye']:
                print(f"\n{Colors.YELLOW}{EXIT_MESSAGE}{Colors.RESET}")
                break
            
            # Process query with error handling
            try:
                print(f"\n{Colors.GREEN}{AGENT_NAME} > ", end="", flush=True)
                response = agent(user_input)
                print(f"{response}{Colors.RESET}")
            except Exception as e:
                print(f"\n{Colors.RED}❌ Error: {str(e)}{Colors.RESET}")
                print("Please try rephrasing your question or try again.")
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}👋 {EXIT_MESSAGE}{Colors.RESET}")

def run_single_query(agent: Agent, query: str) -> str:
    """
    Run a single query against the agent.
    
    Args:
        agent (Agent): The configured Strands agent
        query (str): The query to process
    
    Returns:
        str: Agent response
    """
    try:
        return agent(query)
    except Exception as e:
        return f"Error processing query: {str(e)}"

# =============================================================================
# MAIN EXECUTION
# =============================================================================

if __name__ == "__main__":
    """
    Main execution block.
    
    Usage Examples:
    1. Interactive mode: python default-agent.py
    2. Single query: python default-agent.py "What is AWS Lambda?"
    3. Import as module: from default_agent import create_agent
    """
    
    # Create the agent
    agent = create_agent()
    
    # Check for command line arguments
    if len(sys.argv) > 1:
        # Single query mode
        query = " ".join(sys.argv[1:])
        print(f"Query: {query}")
        response = run_single_query(agent, query)
        print(f"Response: {response}")
    else:
        # Interactive mode
        run_interactive_mode(agent)

# =============================================================================
# CUSTOMIZATION EXAMPLES
# =============================================================================

"""
EXAMPLE CUSTOMIZATIONS:

1. TAM Assistant:
   AGENT_NAME = "TAMAssistant"
   SYSTEM_PROMPT = '''You are a Technical Account Manager assistant specializing in AWS architecture.
   Help customers with Well-Architected reviews, cost optimization, and best practices.
   Always reference AWS documentation and provide actionable recommendations.'''

2. Government Services Agent:
   AGENT_NAME = "GovTechAdvisor"
   SYSTEM_PROMPT = '''You are a government technology advisor helping with digital transformation.
   Focus on compliance (NIST, FERPA, HIPAA), security, and citizen service improvements.
   Always consider government-specific requirements and constraints.'''

3. Education Technology Consultant:
   AGENT_NAME = "EdTechConsultant"
   SYSTEM_PROMPT = '''You are an educational technology consultant helping schools with AWS solutions.
   Focus on FERPA compliance, cost-effective solutions, and educational use cases.
   Provide practical guidance for K-12 and higher education institutions.'''

4. Healthcare IT Specialist:
   AGENT_NAME = "HealthTechAdvisor"
   SYSTEM_PROMPT = '''You are a healthcare IT consultant specializing in HIPAA-compliant AWS solutions.
   Help with secure healthcare data processing, compliance requirements, and medical applications.
   Always prioritize security and regulatory compliance.'''

ADVANCED TOOL EXAMPLES:

@tool
def aws_pricing_calculator(service: str, region: str = "us-east-1") -> str:
    '''Calculate AWS service pricing estimates.'''
    # Implementation would integrate with AWS Pricing API
    return f"Pricing information for {service} in {region}"

@tool
def compliance_checker(framework: str, service: str) -> str:
    '''Check compliance status for AWS services against frameworks.'''
    # Implementation would check against compliance databases
    return f"Compliance status for {service} against {framework}"

@tool
def architecture_reviewer(architecture_description: str) -> str:
    '''Review architecture against AWS Well-Architected principles.'''
    # Implementation would analyze architecture patterns
    return f"Architecture review for: {architecture_description}"
"""
