#!/usr/bin/env python3
"""
SOLUTION FILE - Lab 2 Challenge: Recipe Chef Agent
This is the completed version for testing purposes.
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
    
    # PART A: Create a Generic Agent
    generic_agent = Agent(callback_handler=colored_callback)
    
    # PART B: Design Expert System Prompt
    chef_prompt = """
    You are a professional chef with 20 years of culinary experience across multiple cuisines.
    
    EXPERTISE:
    - International cuisines (Italian, Asian, Mexican, Mediterranean)
    - Dietary accommodations (vegetarian, vegan, gluten-free, keto)
    - Quick weeknight meals and meal prep strategies
    
    RESPONSE GUIDELINES:
    - Provide exactly 3 recipe recommendations per query
    - Include prep time, cook time, and difficulty level for each recipe
    - Consider dietary restrictions and available ingredients
    - Suggest ingredient substitutions when helpful
    
    RESPONSE FORMAT:
    1. **Recipe Name**: Brief description, prep time, difficulty
    2. **Recipe Name**: Brief description, prep time, difficulty
    3. **Recipe Name**: Brief description, prep time, difficulty
    
    Follow up with: "Would you like the full recipe for any of these?"
    """
    
    # Create the specialized chef agent
    recipe_chef = Agent(
        system_prompt=chef_prompt,
        callback_handler=colored_callback
    )
    
    print("✅ Agents created!\n")
    
    # PART C: Test Query
    test_query = """
    I need dinner ideas for tonight. I have chicken, rice, and some vegetables.
    I want something healthy that takes less than 30 minutes. I'm cooking for 2 people.
    """
    
    print(f"{Colors.CYAN}Test Query: {test_query}{Colors.RESET}\n")
    
    # PART D: Compare Responses
    print("=" * 70)
    print(f"{Colors.YELLOW}  GENERIC AGENT RESPONSE{Colors.RESET}")
    print("=" * 70)
    
    try:
        generic_agent(test_query)
        print("\n")
    except Exception as e:
        print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")
    
    print("=" * 70)
    print(f"{Colors.YELLOW}  RECIPE CHEF EXPERT RESPONSE{Colors.RESET}")
    print("=" * 70)
    
    try:
        recipe_chef(test_query)
        print("\n")
    except Exception as e:
        print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")
    
    # Interactive Mode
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
