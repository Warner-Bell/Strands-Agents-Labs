#!/usr/bin/env python3
# Shebang above - allows direct execution on Unix systems
"""
Lab 5: S3 Integration Agent                                 # Module docstring - describes file purpose
Demonstrates AWS S3 operations using the use_aws tool.
"""

from strands import Agent                                   # Import Agent class - core Strands framework component
from strands_tools import use_aws                           # Import use_aws tool - enables AWS API calls via agent
from dotenv import load_dotenv                              # Import load_dotenv - loads .env file variables

# ANSI color codes for terminal output
class Colors:
    CYAN = '\033[96m'       # User query color
    GREEN = '\033[92m'      # Agent response color
    YELLOW = '\033[93m'     # Warning/info color
    RED = '\033[91m'        # Error color
    BOLD = '\033[1m'        # Bold text
    RESET = '\033[0m'       # Reset to default

def main():                                                 # Main function - entry point for script logic
    load_dotenv()                                           # Reads .env file and sets environment variables (AWS credentials)
    
    print("=== Lab 5: AWS S3 Integration ===\n")            # Print header - visual separator for output
    
    # Create AWS-enabled agent
    system_prompt = """
    You are an AWS S3 management assistant.
    
    CAPABILITIES:
    - List S3 buckets in the account
    - Get bucket information and properties
    - Analyze bucket contents and sizes
    - Provide AWS best practices recommendations
    
    INSTRUCTIONS:
    - Use the use_aws tool for all AWS operations
    - Provide clear, actionable information
    - Include security and cost considerations
    - Format responses in a user-friendly way
    """                                                     # System prompt - defines agent as S3 specialist with AWS tool access
    
    # Custom callback for colored streaming output
    def colored_callback(**kwargs):
        data = kwargs.get("data", "")
        if data:
            print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)
    
    print("Creating AWS S3 agent...")
    s3_agent = Agent(
        system_prompt=system_prompt,
        tools=[use_aws],
        callback_handler=colored_callback
    )
    print("✅ S3 agent ready!\n")
    
    # Test S3 operations
    s3_queries = [                                          # List of test prompts - exercises AWS S3 operations
        "List all S3 buckets in my account",                # Query 1 - basic bucket listing
        "Show me details about my S3 buckets including regions",  # Query 2 - detailed bucket info
        "Which S3 buckets might be costing me the most money?",  # Query 3 - cost analysis request
        "Are there any S3 buckets with public access?"      # Query 4 - security audit request
    ]
    
    print("=== Testing S3 Operations ===\n")                # Section header - indicates testing phase
    
    for i, query in enumerate(s3_queries, 1):               # Loop through queries - enumerate provides 1-based index
        print(f"{Colors.CYAN}Query {i}: {query}{Colors.RESET}")  # Cyan query
        print("-" * 60)                                     # Visual separator - 60 dashes for readability
        
        try:
            print("🪣 Querying AWS S3...")
            print(f"{Colors.GREEN}S3 Analysis:\n", end="")
            s3_agent(query)  # Callback handles colored streaming
            print(f"{Colors.RESET}\n")
            
        except Exception as e:                              # Catch any exception - handles failures gracefully
            print(f"❌ Error: {e}")                          # Display error message
            if "credentials" in str(e).lower():             # Check for credential errors - common issue
                print("💡 Run: aws configure")              # Help text - how to configure AWS CLI
            elif "permissions" in str(e).lower():           # Check for permission errors - IAM issue
                print("💡 Check IAM permissions for S3")    # Help text - suggests IAM review
            print()                                         # Empty line for spacing
    
    print("=== What the Agent Did ===")                     # Section header - explains agentic behavior
    print("1. Received natural language query about S3")    # Step 1 - query reception
    print("2. Determined which AWS API calls were needed")  # Step 2 - API selection decision
    print("3. Used use_aws tool with appropriate parameters")  # Step 3 - tool invocation
    print("4. Processed AWS API responses")                 # Step 4 - response parsing
    print("5. Formatted results for human consumption")     # Step 5 - output formatting
    print("\nThe agent automatically handles:")             # Automation benefits header
    print("- AWS API authentication")                       # Benefit 1 - credential management
    print("- Parameter formatting")                         # Benefit 2 - API parameter construction
    print("- Error handling")                               # Benefit 3 - graceful failure handling
    print("- Response parsing")                             # Benefit 4 - JSON to human-readable conversion
    
    print("\n=== Interactive S3 Mode ===")                  # Section header - indicates interactive session
    print("Ask questions about your S3 buckets (type 'quit' to exit):\n")  # User instruction - how to use and exit
    
    try:
        while True:                                         # Infinite loop - runs until user exits
            user_query = input(f"{Colors.CYAN}{Colors.BOLD}S3 query: {Colors.RESET}").strip()  # Cyan prompt
            if user_query.lower() in ['quit', 'exit']:      # Exit check - multiple exit keywords supported
                break                                       # Exit loop - ends program
            if user_query:
                try:
                    print(f"\n{Colors.GREEN}🪣 ", end="")
                    s3_agent(user_query)  # Callback handles colored streaming
                    print(f"{Colors.RESET}\n")
                except Exception as e:                      # Catch any exception - handles failures gracefully
                    print(f"❌ Error: {e}\n")                # Display error message
    except KeyboardInterrupt:                               # Catch Ctrl+C - graceful exit handling
        print(f"\n\n{Colors.YELLOW}👋 Goodbye! Thanks for using S3 Agent.{Colors.RESET}")

if __name__ == "__main__":                                  # Guard clause - only runs when executed directly
    main()                                                  # Execute main function
