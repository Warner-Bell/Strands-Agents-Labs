#!/usr/bin/env python3
# Shebang above - allows direct execution on Unix systems
"""
Lab 3: OpenAI Direct Integration                            # Module docstring - describes file purpose
Demonstrates using OpenAI GPT models via LiteLLM provider.
"""

from strands import Agent                                   # Import Agent class - core Strands framework component
from strands.models.litellm import LiteLLMModel             # Import LiteLLMModel - requires: pip install strands-agents[litellm]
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
    
    print("=== Lab 3: OpenAI Direct Integration ===\n")     # Print header - visual separator for output
    
    # Check for API key - required for OpenAI access
    api_key = os.getenv("OPENAI_API_KEY")                   # Retrieve API key from environment variable
    if not api_key:                                         # Validation check - ensures API key exists
        print("❌ OPENAI_API_KEY not found in environment")  # Error message - missing key notification
        print("💡 Get your API key from: https://platform.openai.com/api-keys")  # Help text - where to get key
        print("💡 Add it to your .env file: OPENAI_API_KEY=sk-...")  # Help text - how to configure
        print("💡 Also install: pip install strands-agents[litellm]")  # Help text - required dependency
        return                                              # Early exit - can't continue without API key
    
    # Configure the OpenAI model via LiteLLM
    print("Configuring OpenAI GPT model via LiteLLM...")    # Status message - indicates model setup starting
    model = LiteLLMModel(                                   # Instantiate LiteLLMModel - creates provider config
        client_args={                                       # Set up authentication using API key
            "api_key": api_key,                             # Get API key from environment variables
        },
        model_id="gpt-4o",                                  # Specify GPT-4o model (latest GPT-4)
        params={                                            # Model configuration parameters
            "temperature": 0.3,                             # Set temperature to 0.3 (lower = more deterministic)
        }
    )
    
    # Custom callback for colored streaming output - intercepts streaming data
    def colored_callback(**kwargs):                         # Callback function - receives streaming events
        data = kwargs.get("data", "")                       # Extract text data from kwargs
        if data:                                            # Only print if there's actual data
            print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)  # Green text, no newline, immediate flush
    
    # Create a general-purpose AI agent with OpenAI model
    agent = Agent(                                          # Instantiate Agent - core Strands component
        model=model,                                        # Use the OpenAI model configured above
        callback_handler=colored_callback                   # Use custom callback for colored streaming
    )
    print("✅ OpenAI agent ready!\n")                       # Success confirmation - agent is ready to use
    
    # Test queries - demonstrates GPT capabilities
    test_queries = [                                        # List of test prompts - demonstrates GPT capabilities
        "What are the key differences between GPT-4 and GPT-3.5?",  # Query 1 - model comparison question
        "Explain quantum computing in simple terms",        # Query 2 - technical explanation request
        "Write a Python function to calculate fibonacci numbers"  # Query 3 - code generation request
    ]
    
    for i, query in enumerate(test_queries, 1):             # Loop through queries - enumerate provides 1-based index
        print(f"=== Test {i} ===")                          # Test header with number
        print(f"{Colors.CYAN}Query: {query}{Colors.RESET}") # Cyan query - displays user question
        print("-" * 50)                                     # Visual separator - 50 dashes for readability
        
        try:                                                # Try block - handles potential API/connection errors
            print(f"{Colors.GREEN}GPT Response: ", end="")  # Green prefix for response
            agent(query)                                    # Call agent - callback handles colored streaming
            print(f"{Colors.RESET}\n")                      # Reset color and add newline after response
        except Exception as e:                              # Catch any exception - handles failures gracefully
            print(f"Error: {e}\n")                          # Display error message
            if "authentication" in str(e).lower():          # Check for auth errors - common issue
                print("💡 Check your OPENAI_API_KEY")       # Help text - suggests checking API key
    
    print("=== Model Information ===")                      # Section header - model configuration summary
    print("Provider: OpenAI via LiteLLM")                   # Info line - identifies provider
    print("Model: GPT-4o")                                  # Info line - identifies model version
    print("Temperature: 0.3")                               # Info line - shows temperature setting
    print("\nBenefits:")                                    # Benefits header - why use OpenAI
    print("- Latest GPT models")                            # Benefit 1 - access to newest models
    print("- Strong general-purpose capabilities")          # Benefit 2 - versatile
    print("- Large context window")                         # Benefit 3 - handles long conversations

if __name__ == "__main__":                                  # Guard clause - only runs when executed directly
    main()                                                  # Execute main function
