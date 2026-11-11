#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║              LAB 9 CHALLENGE: Build a Preferences Agent                      ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  OBJECTIVE: Create an agent that remembers and uses user preferences         ║
║                                                                              ║
║  SKILLS TESTED:                                                              ║
║  - Configuring mem0_memory tool for persistence                              ║
║  - Storing user preferences and information                                  ║
║  - Retrieving relevant memories based on context                             ║
║  - Building personalized agent responses                                     ║
║                                                                              ║
║  INSTRUCTIONS:                                                               ║
║  1. Replace all _____ blanks with the correct code                           ║
║  2. Follow the hints provided in comments                                    ║
║  3. Run the file to test your solution                                       ║
║  4. Compare with memory_agent.py if you get stuck                            ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

from strands import Agent
from dotenv import load_dotenv

# TODO: Import the mem0_memory tool
# HINT: from strands_tools import mem0_memory
# ANSWER FORMAT: mem0_memory
from strands_tools import _____

class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

# TODO: Define a user ID for memory context
# HINT: This should be a unique string identifier
# ANSWER FORMAT: Any string like "user_123" or "my_user"
USER_ID = "_____"

def main():
    load_dotenv()
    
    print("=== Lab 9 Challenge: Preferences Agent ===\n")
    
    # ========================================================================
    # CHALLENGE PART A: Create a System Prompt for Preferences
    # ========================================================================
    # TODO: Write a system prompt that makes the agent:
    # - Remember user preferences (food, music, colors, etc.)
    # - Retrieve preferences when making recommendations
    # - Confirm when preferences are stored
    # HINT: The tool name is "mem0_memory" and actions are "store", "retrieve", "list"
    
    system_prompt = """
    You are a personal preferences assistant.
    
    CAPABILITIES:
    - Remember user preferences using _____ tool with action="_____"
    - Recall preferences using _____ tool with action="_____"
    - List all preferences using _____ tool with action="_____"
    
    PREFERENCE CATEGORIES:
    - Food and drink preferences
    - Music and entertainment
    - Colors and aesthetics
    - Work habits and schedule
    
    GUIDELINES:
    - Always confirm when you save a new preference
    - Use stored preferences to personalize recommendations
    - Be proactive about asking for preferences
    """
    
    def colored_callback(**kwargs):
        data = kwargs.get("data", "")
        if data:
            print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)
    
    # ========================================================================
    # CHALLENGE PART B: Create the Memory-Enabled Agent
    # ========================================================================
    # TODO: Create an agent with the mem0_memory tool
    # HINT: Pass tools as a list: tools=[tool_name]
    # ANSWER FORMAT: system_prompt=system_prompt, tools=[mem0_memory]
    
    print("Creating preferences agent...")
    preferences_agent = Agent(
        system_prompt=_____,
        tools=[_____],
        callback_handler=colored_callback
    )
    print("✅ Preferences agent ready!\n")
    
    # ========================================================================
    # CHALLENGE PART C: Store Initial Preferences
    # ========================================================================
    # TODO: Use the tool directly to store some initial preferences
    # HINT: agent.tool.mem0_memory(action="store", content="...", user_id="...")
    # ANSWER FORMAT: mem0_memory, "store", pref, USER_ID
    
    print(f"{Colors.BLUE}Storing initial preferences...{Colors.RESET}")
    
    initial_preferences = [
        "User prefers Italian food",
        "User likes jazz music",
        "User's favorite color is green",
    ]
    
    for pref in initial_preferences:
        try:
            # TODO: Store each preference
            preferences_agent.tool._____(
                action="_____",
                content=_____,
                user_id=_____
            )
            print(f"{Colors.BLUE}  ✓ Stored: {pref}{Colors.RESET}")
        except Exception as e:
            print(f"{Colors.YELLOW}  ⚠️ Skipped: {e}{Colors.RESET}")
    
    print()
    
    # ========================================================================
    # CHALLENGE PART D: Test Preference Retrieval
    # ========================================================================
    # TODO: Write test queries that should trigger memory retrieval
    # HINT: Ask questions that relate to the preferences you stored above
    # EXAMPLE: "What food should I order?" or "What music do I like?"
    
    test_queries = [
        "_____",  # Ask for a food recommendation
        "_____",  # Ask about music preferences
        "_____",  # Ask what the agent knows about you
    ]
    
    print("=== Testing Preference Retrieval ===\n")
    
    for i, query in enumerate(test_queries, 1):
        print(f"{Colors.CYAN}Test {i}: {query}{Colors.RESET}")
        print("-" * 50)
        
        try:
            print(f"{Colors.GREEN}Agent: ", end="")
            # TODO: Call the agent with the query
            # HINT: Just call the agent like a function: preferences_agent(query)
            _____(_____)
            print(f"{Colors.RESET}\n")
        except Exception as e:
            print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")
    
    # ========================================================================
    # CHALLENGE PART E: Interactive Mode
    # ========================================================================
    
    print("\n=== Interactive Mode ===")
    print("Test your preferences agent (type 'quit' to exit):\n")
    
    try:
        while True:
            user_input = input(f"{Colors.CYAN}{Colors.BOLD}You: {Colors.RESET}").strip()
            
            if user_input.lower() in ['quit', 'exit']:
                break
            
            if not user_input:
                continue
            
            try:
                print(f"\n{Colors.GREEN}Agent: ", end="")
                preferences_agent(user_input)
                print(f"{Colors.RESET}\n")
            except Exception as e:
                print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")
                
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}👋 Goodbye! Your preferences are saved.{Colors.RESET}")
    
    # ========================================================================
    # REFLECTION QUESTIONS
    # ========================================================================
    """
    Q1: How does the agent decide when to store vs retrieve memories?
    A1: _____
    
    Q2: What happens if you restart the agent - are memories preserved?
    A2: _____
    
    Q3: How would you implement memory for multiple users?
    A3: _____
    
    Q4: What are the privacy implications of storing user memories?
    A4: _____
    """

if __name__ == "__main__":
    main()
