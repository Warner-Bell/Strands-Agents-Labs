#!/usr/bin/env python3
# Shebang above - allows direct execution on Unix systems
"""
Lab 1: Interactive Agent Example                            # Module docstring - describes file purpose
This script demonstrates interactive conversation with a Strands agent.
"""

from strands import Agent                                   # Import Agent class - core Strands framework component
from dotenv import load_dotenv                              # Import load_dotenv - loads .env file variables into environment
import os                                                   # Import os module - for environment variable access

# ANSI color codes for terminal output
class Colors:
    CYAN = '\033[96m'       # User input color
    GREEN = '\033[92m'      # Agent response color
    YELLOW = '\033[93m'     # Warning/info color
    RED = '\033[91m'        # Error color
    BOLD = '\033[1m'        # Bold text
    RESET = '\033[0m'       # Reset to default

def main():                                                 # Main function - entry point for script logic
    # Load environment variables
    load_dotenv()                                           # Reads .env file and sets environment variables (AWS credentials, etc.)
    
    print("=== Lab 1: Interactive Strands Agent ===")       # Print header - visual separator for output
    print("Type 'quit' to exit\n")                          # User instruction - how to exit the loop
    
    # Custom callback for colored streaming output
    def colored_callback(**kwargs):
        data = kwargs.get("data", "")
        if data:
            print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)
    
    # Create agent
    try:
        agent = Agent(callback_handler=colored_callback)
        print("✅ Agent ready! Start asking questions...\n")
    except Exception as e:                                  # Catch creation errors - AWS config issues, etc.
        print(f"❌ Error creating agent: {e}")              # Display error - shows what went wrong
        print("💡 Make sure AWS credentials are configured") # Help text - common fix suggestion
        return                                              # Early exit - can't continue without agent
    
    # Interactive loop
    conversation_count = 0                                  # Counter - tracks number of exchanges for stats
    
    while True:                                             # Infinite loop - runs until user exits
        try:                                                # Try block - handles input/response errors
            # Get user input
            user_input = input(f"{Colors.CYAN}{Colors.BOLD}You: {Colors.RESET}").strip()  # Cyan prompt
            
            # Check for exit
            if user_input.lower() in ['quit', 'exit', 'bye']: # Exit check - multiple exit keywords supported
                print("\n👋 Goodbye!")                      # Farewell message
                break                                       # Exit loop - ends program
            
            if not user_input:                              # Empty input check - user pressed Enter without text
                print("Please enter a question or 'quit' to exit.\n")  # Prompt for valid input
                continue                                    # Skip to next iteration - don't send empty query
            
            # Get agent response
            print(f"{Colors.GREEN}{Colors.BOLD}Agent: {Colors.RESET}", end="", flush=True)
            agent(user_input)  # Callback handles colored streaming
            print("\n")  # Newline after response
            
            conversation_count += 1                         # Increment counter - track conversation length
            
            # Show conversation stats every 5 exchanges
            if conversation_count % 5 == 0:                 # Modulo check - triggers every 5th exchange
                print(f"💬 Conversation exchanges: {conversation_count}\n")  # Display stats - user engagement feedback
                
        except KeyboardInterrupt:                           # Catch Ctrl+C - allows graceful exit
            print("\n\n👋 Goodbye!")                        # Farewell message
            break                                           # Exit loop - ends program
        except Exception as e:                              # Catch other errors - API failures, etc.
            print(f"\n❌ Error: {e}\n")                     # Display error message
            print("💡 Try rephrasing your question or check your connection.\n")  # Help text - recovery suggestions

if __name__ == "__main__":                                  # Guard clause - only runs when executed directly
    main()                                                  # Execute main function
