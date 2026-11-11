#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║              LAB 5 CHALLENGE: Build an AWS Service Agent                     ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  OBJECTIVE: Create an agent that can interact with multiple AWS services     ║
║                                                                              ║
║  SKILLS TESTED:                                                              ║
║  - Using the use_aws tool for AWS API calls                                  ║
║  - Writing system prompts for AWS operations                                 ║
║  - Handling AWS service responses                                            ║
║  - Understanding AWS service integration patterns                            ║
║                                                                              ║
║  PREREQUISITES:                                                              ║
║  - AWS credentials configured (aws configure)                                ║
║  - Appropriate IAM permissions for services you want to query                ║
║                                                                              ║
║  INSTRUCTIONS:                                                               ║
║  1. Replace all _____ blanks with the correct code                           ║
║  2. Follow the hints provided in comments                                    ║
║  3. Run the file to test your solution                                       ║
║  4. Compare with s3_agent.py if you get stuck                                ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

# ============================================================================
# SECTION 1: IMPORTS
# ============================================================================
from strands import Agent
from dotenv import load_dotenv

# TODO: Import the use_aws tool from strands_tools
# HINT: from strands_tools import use_aws
from strands_tools import _____

class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

def main():
    load_dotenv()
    
    print("=== Lab 5 Challenge: AWS Multi-Service Agent ===\n")
    
    # ========================================================================
    # CHALLENGE PART A: Design a Multi-Service System Prompt
    # ========================================================================
    # TODO: Create a system prompt for an AWS infrastructure assistant
    #
    # Your agent should be able to help with:
    # - S3 bucket operations (list, analyze)
    # - EC2 instance information (list, status)
    # - Lambda function details (list, configurations)
    # - IAM user/role information (list, policies)
    #
    # HINT: Define capabilities, instructions, and safety guidelines
    
    system_prompt = """
    You are an AWS infrastructure assistant.
    
    CAPABILITIES:
    - List and analyze _____ buckets
    - Query _____ instance information
    - Retrieve _____ function details
    - Check _____ users and roles
    
    INSTRUCTIONS:
    - Use the _____ tool for all AWS operations
    - Provide clear, actionable information
    - Include _____ and _____ considerations
    - Format responses in a user-friendly way
    
    SAFETY GUIDELINES:
    - Only perform _____ operations (no modifications)
    - Warn about potential _____ implications
    - Suggest _____ best practices when relevant
    """
    
    def colored_callback(**kwargs):
        data = kwargs.get("data", "")
        if data:
            print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)
    
    # ========================================================================
    # CHALLENGE PART B: Create the AWS Agent
    # ========================================================================
    # TODO: Create an agent with the use_aws tool
    # HINT: Pass system_prompt, tools list, and callback_handler
    
    print("Creating AWS infrastructure agent...")
    aws_agent = _____(
        system_prompt=_____,
        tools=[_____],
        callback_handler=_____
    )
    print("✅ AWS agent ready!\n")
    
    # ========================================================================
    # CHALLENGE PART C: Write Test Queries
    # ========================================================================
    # TODO: Write queries that test different AWS services
    # HINT: Start with read-only operations that are safe to run
    
    test_queries = [
        # Query 1: S3 - List buckets
        "_____",
        
        # Query 2: EC2 - List instances (if you have any)
        "_____",
        
        # Query 3: Lambda - List functions (if you have any)
        "_____",
        
        # Query 4: IAM - List users or roles
        "_____",
    ]
    
    print("=== Testing AWS Operations ===\n")
    print(f"{Colors.YELLOW}Note: Some queries may return empty results if you")
    print(f"don't have those resources in your AWS account.{Colors.RESET}\n")
    
    for i, query in enumerate(test_queries, 1):
        print(f"{Colors.CYAN}Query {i}: {query}{Colors.RESET}")
        print("-" * 60)
        
        try:
            print(f"{Colors.GREEN}AWS Response:\n", end="")
            # TODO: Call the agent with the query
            _____(_____)
            print(f"{Colors.RESET}\n")
        except Exception as e:
            print(f"{Colors.RED}Error: {e}{Colors.RESET}")
            # TODO: Add helpful error messages for common issues
            if "credentials" in str(e).lower():
                print(f"{Colors.YELLOW}💡 Run: aws configure{Colors.RESET}")
            elif "permission" in str(e).lower() or "access" in str(e).lower():
                print(f"{Colors.YELLOW}💡 Check your IAM permissions{Colors.RESET}")
            print()
    
    # ========================================================================
    # CHALLENGE PART D: Understanding the use_aws Tool
    # ========================================================================
    """
    HOW THE use_aws TOOL WORKS:
    
    The use_aws tool allows the agent to make AWS API calls. The agent:
    1. Interprets your natural language query
    2. Determines which AWS service and API call is needed
    3. Constructs the appropriate boto3 call
    4. Executes the call and returns results
    
    EXAMPLE MAPPINGS:
    - "List S3 buckets" → s3.list_buckets()
    - "Show EC2 instances" → ec2.describe_instances()
    - "Get Lambda functions" → lambda.list_functions()
    
    The agent handles:
    - Service selection
    - Parameter formatting
    - Response parsing
    - Error handling
    """
    
    # ========================================================================
    # CHALLENGE PART E: Interactive Mode
    # ========================================================================
    print("\n=== Interactive AWS Mode ===")
    print("Ask questions about your AWS infrastructure (type 'quit' to exit):\n")
    
    try:
        while True:
            user_query = input(f"{Colors.CYAN}{Colors.BOLD}AWS query: {Colors.RESET}").strip()
            if user_query.lower() in ['quit', 'exit']:
                break
            if user_query:
                try:
                    print(f"\n{Colors.GREEN}☁️  ", end="")
                    aws_agent(user_query)
                    print(f"{Colors.RESET}\n")
                except Exception as e:
                    print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}👋 Goodbye!{Colors.RESET}")
    
    # ========================================================================
    # REFLECTION QUESTIONS
    # ========================================================================
    """
    Q1: What AWS services did you successfully query?
    A1: _____
    
    Q2: What IAM permissions would be needed for a production version of this agent?
    A2: _____
    
    Q3: How would you modify this agent to also perform write operations safely?
    A3: _____
    
    Q4: What security considerations should you keep in mind when using AWS tools?
    A4: _____
    """

if __name__ == "__main__":
    main()
