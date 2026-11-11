#!/usr/bin/env python3
# Shebang above - allows direct execution on Unix systems
"""
Lab 1: Basic Agent Example                                  # Module docstring - describes file purpose
This script demonstrates creating and using a basic Strands agent.
"""

from strands import Agent                                   # Import Agent class - core Strands framework component
from dotenv import load_dotenv                              # Import load_dotenv - loads .env file variables into environment
import os                                                   # Import os module - for environment variable access

# ANSI color codes for terminal output
class Colors:
    CYAN = '\033[96m'       # User query color
    GREEN = '\033[92m'      # Agent response color
    YELLOW = '\033[93m'     # Warning/info color
    RED = '\033[91m'        # Error color
    BOLD = '\033[1m'        # Bold text
    RESET = '\033[0m'       # Reset to default

def main():                                                 # Main function - entry point for script logic
    # Load environment variables
    load_dotenv()                                           # Reads .env file and sets environment variables (AWS credentials, etc.)
    
    print("=== Lab 1: Basic Strands Agent ===\n")           # Print header - visual separator for output
    
    # Custom callback for colored streaming output
    def colored_callback(**kwargs):
        data = kwargs.get("data", "")
        if data:
            print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)
    
    # Step 1: Create a basic agent (uses AWS Bedrock by default)
    print("Step 1: Creating basic agent...")
    agent = Agent(callback_handler=colored_callback)
    print("✅ Agent created successfully!\n")
    
    # Step 2: Test basic queries
    test_queries = [                                        # List of test prompts - demonstrates agent capabilities
        "What is artificial intelligence?",                 # Query 1 - basic AI definition request
        "Explain machine learning in simple terms",         # Query 2 - ML explanation request
        "How does natural language processing work?"        # Query 3 - NLP explanation request
    ]
    
    print("Step 2: Testing basic queries...\n")             # Status message - indicates testing phase starting
    
    for i, query in enumerate(test_queries, 1):             # Loop through queries - enumerate provides 1-based index
        print(f"{Colors.CYAN}{Colors.BOLD}Query {i}: {query}{Colors.RESET}")  # Cyan query
        print("-" * 50)                                     # Visual separator - 50 dashes for readability
        
        try:
            print(f"{Colors.GREEN}Response: ", end="")
            agent(query)                                    # Callback handles colored streaming
            print(f"{Colors.RESET}\n")  # Reset color and newline
        except Exception as e:                              # Catch any exception - handles failures gracefully
            print(f"Error: {e}\n")                          # Display error message
            print("💡 Tip: Make sure AWS credentials are configured")  # Help text - common fix suggestion
            print("Run: aws configure\n")                   # Command hint - how to configure AWS CLI
    
    print("=== Lab 1 Complete! ===")                        # Completion message - indicates script finished
    print("Next: Try running interactive_agent.py")         # Next step guidance - directs user to next exercise

if __name__ == "__main__":                                  # Guard clause - only runs when executed directly (not imported)
    main()                                                  # Execute main function
