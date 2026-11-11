#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                LAB 2 CHALLENGE: Build Your Own Expert Agent                  ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  OBJECTIVE: Create a "Recipe Chef" agent that recommends recipes             ║
║                                                                              ║
║  SKILLS TESTED:                                                              ║
║  - Writing effective system prompts with persona and guidelines              ║
║  - Structuring agent responses with specific formats                         ║
║  - Comparing generic vs specialized agent behavior                           ║
║                                                                              ║
║  INSTRUCTIONS:                                                               ║
║  1. Replace all _____ blanks with the correct code                           ║
║  2. Follow the hints provided in comments                                    ║
║  3. Run the file to test your solution                                       ║
║  4. Compare with ai_expert.py if you get stuck                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

from strands import Agent
from dotenv import load_dotenv

class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

def main():
    load_dotenv()
    
    print("=== Lab 2 Challenge: Recipe Chef Agent ===\n")
    
    def colored_callback(**kwargs):
        data = kwargs.get("data", "")
        if data:
            print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)
    
    # ========================================================================
    # CHALLENGE PART A: Create a Generic Agent (for comparison)
    # ========================================================================
    # TODO: Create a basic agent with no system prompt
    # HINT: Just pass the callback_handler parameter
    # HINT: The pattern is: Agent(callback_handler=your_callback_function)
    generic_agent = Agent(callback_handler=_____)
    
    # ========================================================================
    # CHALLENGE PART B: Design Your Expert System Prompt
    # ========================================================================
    # TODO: Create a detailed system prompt for a Recipe Chef expert
    # 
    # Your system prompt should include:
    # 1. PERSONA: Who is this agent? (e.g., "professional chef with 20 years experience")
    # 2. EXPERTISE: What does it know? (e.g., cuisines, dietary restrictions, techniques)
    # 3. RESPONSE FORMAT: How should it structure answers? (e.g., "provide exactly 3 recipes")
    # 4. GUIDELINES: Any rules to follow? (e.g., "always include prep time")
    #
    # HINT: Look at ai_expert.py for a good system prompt structure
    
    chef_prompt = """
    You are a _____
    
    EXPERTISE:
    - _____
    - _____
    - _____
    
    RESPONSE GUIDELINES:
    - Provide exactly _____ recipe recommendations per query
    - Include _____ for each recipe
    - Consider dietary restrictions and _____
    - _____
    
    RESPONSE FORMAT:
    1. **Recipe Name**: Brief description, prep time, difficulty
    2. **Recipe Name**: Brief description, prep time, difficulty
    3. **Recipe Name**: Brief description, prep time, difficulty
    
    Follow up with: "_____"
    """
    
    # TODO: Create the specialized chef agent with your system prompt
    # HINT: Pass both system_prompt and callback_handler to Agent()
    # HINT: The pattern is: Agent(system_prompt=your_prompt, callback_handler=your_callback)
    recipe_chef = _____(
        system_prompt=_____,
        callback_handler=_____
    )
    
    print("✅ Agents created!\n")
    
    # ========================================================================
    # CHALLENGE PART C: Test Query
    # ========================================================================
    # TODO: Write a test query that would benefit from chef expertise
    # HINT: Include constraints like dietary needs, time limits, or skill level
    test_query = """
    _____
    """
    
    print(f"{Colors.CYAN}Test Query: {test_query}{Colors.RESET}\n")
    
    # ========================================================================
    # CHALLENGE PART D: Compare Responses
    # ========================================================================
    print("=" * 70)
    print(f"{Colors.YELLOW}  GENERIC AGENT RESPONSE{Colors.RESET}")
    print("=" * 70)
    
    # TODO: Call the generic agent with the test query
    # HINT: Call it like a function
    try:
        _____(_____)
        print("\n")
    except Exception as e:
        print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")
    
    print("=" * 70)
    print(f"{Colors.YELLOW}  RECIPE CHEF EXPERT RESPONSE{Colors.RESET}")
    print("=" * 70)
    
    # TODO: Call the recipe chef agent with the same test query
    try:
        _____(_____)
        print("\n")
    except Exception as e:
        print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")
    
    # ========================================================================
    # CHALLENGE PART E: Analysis Questions (answer in comments)
    # ========================================================================
    """
    REFLECTION QUESTIONS - Answer these after running your code:
    
    Q1: How did the generic agent's response differ from the chef expert?
    A1: _____
    
    Q2: What parts of your system prompt had the biggest impact on response quality?
    A2: _____
    
    Q3: What would you add to make the chef agent even more helpful?
    A3: _____
    """
    
    # ========================================================================
    # BONUS CHALLENGE: Interactive Mode
    # ========================================================================
    print("\n=== Interactive Mode ===")
    print("Ask the Recipe Chef for recommendations (type 'quit' to exit):\n")
    
    try:
        while True:
            user_query = input(f"{Colors.CYAN}{Colors.BOLD}Your request: {Colors.RESET}").strip()
            if user_query.lower() in ['quit', 'exit']:
                break
            if user_query:
                try:
                    print(f"\n{Colors.GREEN}Chef: ", end="")
                    recipe_chef(user_query)
                    print(f"{Colors.RESET}\n")
                except Exception as e:
                    print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}👋 Bon appétit!{Colors.RESET}")

if __name__ == "__main__":
    main()
