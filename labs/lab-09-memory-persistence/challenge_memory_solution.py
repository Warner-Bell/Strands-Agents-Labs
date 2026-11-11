#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║            LAB 9 CHALLENGE SOLUTION: Build a Preferences Agent               ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  This is the completed solution for reference.                               ║
║  Try to complete challenge_memory.py on your own first!                      ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

from strands import Agent
from dotenv import load_dotenv
from strands_tools import mem0_memory

class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

USER_ID = "lab9_user"


def main():
    load_dotenv()
    
    print("=== Lab 9 Challenge Solution: Preferences Agent ===\n")
    
    system_prompt = """
    You are a personal preferences assistant.
    
    CAPABILITIES:
    - Remember user preferences using mem0_memory tool with action="store"
    - Recall preferences using mem0_memory tool with action="retrieve"
    - List all preferences using mem0_memory tool with action="list"
    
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

    print("Creating preferences agent...")
    preferences_agent = Agent(
        system_prompt=system_prompt,
        tools=[mem0_memory],
        callback_handler=colored_callback
    )
    print("✅ Preferences agent ready!\n")
    
    print(f"{Colors.BLUE}Storing initial preferences...{Colors.RESET}")
    
    initial_preferences = [
        "User prefers Italian food",
        "User likes jazz music",
        "User's favorite color is green",
    ]
    
    for pref in initial_preferences:
        try:
            preferences_agent.tool.mem0_memory(
                action="store",
                content=pref,
                user_id=USER_ID
            )
            print(f"{Colors.BLUE}  ✓ Stored: {pref}{Colors.RESET}")
        except Exception as e:
            print(f"{Colors.YELLOW}  ⚠️ Skipped: {e}{Colors.RESET}")
    
    print()
    
    test_queries = [
        "What food should I order for dinner?",
        "What kind of music do I like?",
        "What do you know about my preferences?",
    ]
    
    print("=== Testing Preference Retrieval ===\n")
    
    for i, query in enumerate(test_queries, 1):
        print(f"{Colors.CYAN}Test {i}: {query}{Colors.RESET}")
        print("-" * 50)
        
        try:
            print(f"{Colors.GREEN}Agent: ", end="")
            preferences_agent(query)
            print(f"{Colors.RESET}\n")
        except Exception as e:
            print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")
    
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


if __name__ == "__main__":
    main()
