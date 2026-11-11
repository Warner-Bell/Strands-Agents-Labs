#!/usr/bin/env python3
# Shebang above - allows direct execution on Unix systems
"""
Lab 3: Anthropic Direct Integration                         # Module docstring - describes file purpose
Demonstrates using Anthropic Claude models directly.
"""

from strands import Agent                                   # Import Agent class - core Strands framework component
from strands.models.anthropic import AnthropicModel         # Import AnthropicModel - requires: pip install strands-agents[anthropic]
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
    load_dotenv()                                           # Reads .env file and sets environment variables
    
    print("=== Lab 3: Anthropic Direct Integration ===\n")  # Print header - visual separator for output
    
    # Check for API key - required for direct Anthropic access
    api_key = os.getenv("ANTHROPIC_API_KEY")                # Retrieve API key from environment variable
    if not api_key:                                         # Validation check - ensures API key exists
        print("❌ ANTHROPIC_API_KEY not found in environment")  # Error message - missing key notification
        print("💡 Get your API key from: https://console.anthropic.com")  # Help text - where to get key
        print("💡 Add it to your .env file: ANTHROPIC_API_KEY=sk-ant-...")  # Help text - how to configure
        print("💡 Also install: pip install strands-agents[anthropic]")  # Help text - required dependency
        return                                              # Early exit - can't continue without API key
    
    # Configure the Anthropic language model (Claude)
    print("Configuring direct Anthropic Claude model...")   # Status message - indicates model setup starting
    model = AnthropicModel(                                 # Instantiate AnthropicModel - creates provider config
        client_args={                                       # Set up authentication using API key from environment
            "api_key": api_key,                             # Get API key from environment variables
        },
        max_tokens=1028,                                    # Set maximum response length to 1028 tokens
        model_id="claude-sonnet-4-5-20250929",              # Specify which Claude model version to use (current flagship)
        params={                                            # Model configuration parameters
            "temperature": 0.3,                             # Set temperature to 0.3 (lower = more deterministic)
        }
    )
    
    # Custom callback for colored streaming output - intercepts streaming data
    def colored_callback(**kwargs):                         # Callback function - receives streaming events
        data = kwargs.get("data", "")                       # Extract text data from kwargs
        if data:                                            # Only print if there's actual data
            print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)  # Green text, no newline, immediate flush
    
    # Create a general-purpose AI agent with Anthropic model
    agent = Agent(                                          # Instantiate Agent - core Strands component
        model=model,                                        # Use the Anthropic model configured above
        callback_handler=colored_callback                   # Use custom callback for colored streaming
    )
    print("✅ Anthropic agent ready!\n")                    # Success confirmation - agent is ready to use
    
    # Test queries
    test_queries = [                                        # List of test prompts - demonstrates Claude capabilities
        "What are the key differences between Claude and GPT models?",  # Query 1 - model comparison question
        "Explain quantum computing in simple terms",        # Query 2 - technical explanation request
        "Write a Python function to calculate fibonacci numbers"  # Query 3 - code generation request
    ]
    
    for i, query in enumerate(test_queries, 1):             # Loop through queries - enumerate provides 1-based index
        print(f"=== Test {i} ===")                          # Test header with number
        print(f"{Colors.CYAN}Query: {query}{Colors.RESET}") # Cyan query
        print("-" * 50)                                     # Visual separator - 50 dashes for readability
        
        try:
            print(f"{Colors.GREEN}Claude Response: ", end="")
            agent(query)  # Callback handles colored streaming
            print(f"{Colors.RESET}\n")
        except Exception as e:                              # Catch any exception - handles failures gracefully
            print(f"Error: {e}\n")                          # Display error message
            if "authentication" in str(e).lower():          # Check for auth errors - common issue
                print("💡 Check your ANTHROPIC_API_KEY")    # Help text - suggests checking API key
    
    print("=== Model Information ===")                      # Section header - model configuration summary
    print("Provider: Anthropic Direct API")                 # Info line - identifies provider (not Bedrock)
    print("Model: Claude Sonnet 4.5")                        # Info line - identifies model version
    print("Temperature: 0.3")                               # Info line - shows temperature setting
    print("Max Tokens: 1028")                               # Info line - shows token limit
    print("\nBenefits:")                                    # Benefits header - why use direct Anthropic
    print("- Latest Claude models first")                   # Benefit 1 - early access to new models
    print("- Direct relationship with Anthropic")           # Benefit 2 - no intermediary (AWS)
    print("- Specialized Claude features")                  # Benefit 3 - full feature access

if __name__ == "__main__":                                  # Guard clause - only runs when executed directly
    main()                                                  # Execute main function
