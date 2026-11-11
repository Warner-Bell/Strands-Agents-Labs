#!/usr/bin/env python3
# Shebang above - allows direct execution on Unix systems
"""
Lab 9: Memory Agent with Persistence                        # Module docstring - describes file purpose
Demonstrates creating agents that remember information across sessions.
"""

from strands import Agent                                   # Import Agent class - core Strands framework component
from strands_tools import mem0_memory                       # Import mem0_memory tool - enables persistent memory
from dotenv import load_dotenv                              # Import load_dotenv - loads .env file variables

# ANSI color codes for terminal output
class Colors:
    CYAN = '\033[96m'       # User query color
    GREEN = '\033[92m'      # Agent response color
    YELLOW = '\033[93m'     # Warning/info color
    RED = '\033[91m'        # Error color
    BLUE = '\033[94m'       # Memory info color
    MAGENTA = '\033[95m'    # System info color
    BOLD = '\033[1m'        # Bold text
    RESET = '\033[0m'       # Reset to default

# Configuration
USER_ID = "demo_user"  # In production, this would come from authentication

def main():                                                 # Main function - entry point for script logic
    load_dotenv()                                           # Reads .env file and sets environment variables
    
    print("=== Lab 9: Memory Agent with Persistence ===\n")
    
    # ========================================================================
    # STEP 1: Create System Prompt for Memory-Aware Agent
    # ========================================================================
    
    system_prompt = """
    You are a helpful personal assistant with memory capabilities.
    
    CAPABILITIES:
    - Remember information the user tells you (use mem0_memory with action="store")
    - Recall relevant information when needed (use mem0_memory with action="retrieve")
    - List all memories when asked (use mem0_memory with action="list")
    
    MEMORY GUIDELINES:
    - When the user shares personal information, preferences, or facts, store them
    - Before answering questions about the user, retrieve relevant memories
    - Be proactive about using your memory to personalize responses
    - Always confirm when you've stored new information
    
    RESPONSE STYLE:
    - Be friendly and conversational
    - Reference memories naturally in conversation
    - Acknowledge when you remember something about the user
    """
    
    # ========================================================================
    # STEP 2: Create Callback Handler
    # ========================================================================
    
    def colored_callback(**kwargs):
        data = kwargs.get("data", "")
        if data:
            print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)
    
    # ========================================================================
    # STEP 3: Create Memory-Enabled Agent
    # ========================================================================
    
    print("Creating memory-enabled agent...")
    print(f"{Colors.MAGENTA}User ID: {USER_ID}{Colors.RESET}")
    
    try:
        memory_agent = Agent(
            system_prompt=system_prompt,
            tools=[mem0_memory],
            callback_handler=colored_callback
        )
        print("✅ Memory agent ready!\n")
    except Exception as e:
        print(f"{Colors.RED}❌ Error creating agent: {e}{Colors.RESET}")
        print("💡 Make sure you have the required dependencies installed")
        return
    
    # ========================================================================
    # STEP 4: Initialize User Context
    # ========================================================================
    
    print(f"{Colors.BLUE}Initializing memory context for user...{Colors.RESET}")
    try:
        # Store initial context
        memory_agent.tool.mem0_memory(
            action="store",
            content=f"This is a new session with user {USER_ID}",
            user_id=USER_ID
        )
        print(f"{Colors.BLUE}✅ Memory context initialized{Colors.RESET}\n")
    except Exception as e:
        print(f"{Colors.YELLOW}⚠️  Memory initialization skipped: {e}{Colors.RESET}\n")
    
    # ========================================================================
    # STEP 5: Demonstrate Memory Operations
    # ========================================================================
    
    print("=== Memory Demonstration ===\n")
    
    demo_interactions = [
        "Remember that my name is Alex and I'm a software developer",
        "I prefer dark mode in all my applications",
        "What do you know about me?",
    ]
    
    for i, interaction in enumerate(demo_interactions, 1):
        print(f"{Colors.CYAN}Demo {i}: {interaction}{Colors.RESET}")
        print("-" * 50)
        
        try:
            print(f"{Colors.GREEN}Agent: ", end="")
            memory_agent(interaction)
            print(f"{Colors.RESET}\n")
        except Exception as e:
            print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")
    
    # ========================================================================
    # STEP 6: Explain Memory Operations
    # ========================================================================
    
    print("=== How Memory Works ===")
    print("""
    📝 STORE: Save information for later
       agent.tool.mem0_memory(action="store", content="...", user_id="...")
    
    🔍 RETRIEVE: Find relevant memories
       agent.tool.mem0_memory(action="retrieve", query="...", user_id="...")
    
    📋 LIST: Show all stored memories
       agent.tool.mem0_memory(action="list", user_id="...")
    
    💡 The agent automatically decides when to use each operation!
    """)
    
    # ========================================================================
    # STEP 7: Interactive Mode
    # ========================================================================
    
    print("\n=== Interactive Mode ===")
    print("Chat with your memory-enabled agent!")
    print("Try: 'Remember that...', 'What do you know about...', 'List my memories'")
    print("Type 'quit' to exit\n")
    
    try:
        while True:
            user_input = input(f"{Colors.CYAN}{Colors.BOLD}You: {Colors.RESET}").strip()
            
            if user_input.lower() in ['quit', 'exit']:
                break
            
            if not user_input:
                continue
            
            # Special commands
            if user_input.lower() == 'memories':
                print(f"\n{Colors.BLUE}Fetching all memories...{Colors.RESET}")
                try:
                    memories = memory_agent.tool.mem0_memory(
                        action="list",
                        user_id=USER_ID
                    )
                    print(f"{Colors.BLUE}Memories: {memories}{Colors.RESET}\n")
                except Exception as e:
                    print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")
                continue
            
            try:
                print(f"\n{Colors.GREEN}Agent: ", end="")
                memory_agent(user_input)
                print(f"{Colors.RESET}\n")
            except Exception as e:
                print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")
                
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}👋 Goodbye! Your memories are saved.{Colors.RESET}")

if __name__ == "__main__":                                  # Guard clause - only runs when executed directly
    main()                                                  # Execute main function
