#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                    LAB 1 CHALLENGE: Build Your Own Agent                     ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  OBJECTIVE: Create a "Study Buddy" agent that helps students learn           ║
║                                                                              ║
║  SKILLS TESTED:                                                              ║
║  - Importing the Strands Agent class                                         ║
║  - Loading environment variables                                             ║
║  - Creating an agent with a custom system prompt                             ║
║  - Running the agent with user input                                         ║
║                                                                              ║
║  INSTRUCTIONS:                                                               ║
║  1. Replace all _____ blanks with the correct code                           ║
║  2. Follow the hints provided in comments                                    ║
║  3. Run the file to test your solution                                       ║
║  4. Compare with basic_agent.py if you get stuck                             ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

# ============================================================================
# SECTION 1: IMPORTS
# ============================================================================
# TODO: Import the Agent class from the strands package
# HINT: The pattern is: from <package> import <class>
# HINT: The package is "strands" and the class is "Agent"
from _____ import _____

# TODO: Import load_dotenv to load environment variables
# HINT: The package is "dotenv" and the function is "load_dotenv"
from _____ import _____

# ============================================================================
# SECTION 2: COLORS (provided for you)
# ============================================================================
class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

# ============================================================================
# SECTION 3: MAIN FUNCTION
# ============================================================================
def main():
    # TODO: Load environment variables from .env file
    # HINT: Call the function you imported above with no arguments: function_name()
    _____()
    
    print("=== Lab 1 Challenge: Study Buddy Agent ===\n")
    
    # ========================================================================
    # CHALLENGE PART A: Create a System Prompt
    # ========================================================================
    # TODO: Write a system prompt that makes the agent act as a study buddy
    # HINT: Define the agent's role, expertise, and how it should respond
    # HINT: Good system prompts include: role, capabilities, and guidelines
    # HINT: Write 3-5 sentences describing how the agent should behave
    system_prompt = """
    _____
    _____
    _____
    """
    
    # ========================================================================
    # CHALLENGE PART B: Create Callback Handler
    # ========================================================================
    # TODO: Create a callback function for colored streaming output
    # HINT: Extract "data" from kwargs using kwargs.get("data", "")
    # HINT: Print the data in GREEN color with flush=True
    def colored_callback(**kwargs):
        data = kwargs.get("_____", "")
        if data:
            print(f"{Colors._____}{data}{Colors.RESET}", end="", flush=_____)
    
    # ========================================================================
    # CHALLENGE PART C: Create the Agent
    # ========================================================================
    # TODO: Create an Agent instance with your system prompt and callback
    # HINT: The pattern is: ClassName(param1=value1, param2=value2)
    # HINT: Use the variable names from above: system_prompt and colored_callback
    # HINT: Agent() accepts system_prompt= and callback_handler= parameters
    try:
        study_buddy = _____(
            system_prompt=_____,
            callback_handler=_____
        )
        print(f"{Colors.GREEN}✅ Study Buddy ready!{Colors.RESET}\n")
    except Exception as e:
        print(f"{Colors.RED}❌ Error creating agent: {e}{Colors.RESET}")
        return
    
    # ========================================================================
    # CHALLENGE PART D: Interactive Loop
    # ========================================================================
    print("Ask your Study Buddy anything! (type 'quit' to exit)\n")
    
    try:
        while True:
            # Get user input (provided for you)
            user_input = input(f"{Colors.CYAN}{Colors.BOLD}You: {Colors.RESET}").strip()
            
            # TODO: Check if user wants to exit
            # HINT: Check if user_input.lower() equals "quit" or "exit"
            if user_input.lower() in ["_____", "_____"]:
                break
            
            if not user_input:
                continue
            
            # TODO: Call the agent with the user's input
            # HINT: The agent variable is named "study_buddy"
            # HINT: Call it like a function: agent_name(user_input)
            print(f"{Colors.GREEN}{Colors.BOLD}Study Buddy: {Colors.RESET}", end="")
            _____(_____)
            print("\n")
            
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}👋 Goodbye! Happy studying!{Colors.RESET}")

# ============================================================================
# SECTION 4: ENTRY POINT
# ============================================================================
# TODO: Add the standard Python entry point guard
# HINT: This checks if the script is run directly (not imported)
# HINT: The pattern is: if __name__ == "__main__":
if _____ == "_____":
    _____()
