#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║            LAB 5 CHALLENGE SOLUTION: Build an AWS Service Agent              ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  This is the completed solution for reference.                               ║
║  Try to complete challenge_aws.py on your own first!                         ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

from strands import Agent
from dotenv import load_dotenv
from strands_tools import use_aws

class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    RESET = '\033[0m'


def main():
    load_dotenv()
    
    print("=== Lab 5 Challenge Solution: AWS Multi-Service Agent ===\n")
    
    system_prompt = """
    You are an AWS infrastructure assistant.
    
    CAPABILITIES:
    - List and analyze S3 buckets
    - Query EC2 instance information
    - Retrieve Lambda function details
    - Check IAM users and roles
    
    INSTRUCTIONS:
    - Use the use_aws tool for all AWS operations
    - Provide clear, actionable information
    - Include security and cost considerations
    - Format responses in a user-friendly way
    
    SAFETY GUIDELINES:
    - Only perform read-only operations (no modifications)
    - Warn about potential security implications
    - Suggest AWS best practices when relevant
    """
    
    def colored_callback(**kwargs):
        data = kwargs.get("data", "")
        if data:
            print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)
    
    print("Creating AWS infrastructure agent...")
    aws_agent = Agent(
        system_prompt=system_prompt,
        tools=[use_aws],
        callback_handler=colored_callback
    )
    print("✅ AWS agent ready!\n")
    
    test_queries = [
        "List all my S3 buckets",
        "Show me my EC2 instances",
        "List my Lambda functions",
        "Show me my IAM users",
    ]
    
    print("=== Testing AWS Operations ===\n")
    print(f"{Colors.YELLOW}Note: Some queries may return empty results if you")
    print(f"don't have those resources in your AWS account.{Colors.RESET}\n")
    
    for i, query in enumerate(test_queries, 1):
        print(f"{Colors.CYAN}Query {i}: {query}{Colors.RESET}")
        print("-" * 60)
        
        try:
            print(f"{Colors.GREEN}AWS Response:\n", end="")
            aws_agent(query)
            print(f"{Colors.RESET}\n")
        except Exception as e:
            print(f"{Colors.RED}Error: {e}{Colors.RESET}")
            if "credentials" in str(e).lower():
                print(f"{Colors.YELLOW}💡 Run: aws configure{Colors.RESET}")
            elif "permission" in str(e).lower() or "access" in str(e).lower():
                print(f"{Colors.YELLOW}💡 Check your IAM permissions{Colors.RESET}")
            print()
    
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


if __name__ == "__main__":
    main()
