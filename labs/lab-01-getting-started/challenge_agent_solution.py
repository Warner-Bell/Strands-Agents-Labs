#!/usr/bin/env python3
"""
SOLUTION FILE - Lab 1 Challenge: Study Buddy Agent
This is the completed version for testing purposes.

Try to complete challenge_agent.py on your own first - compare against
this only if you get stuck. (Previously the only Lab 1-12 challenge
without a matching *_solution.py file; added for parity with the rest of
the labs.)
"""

# ============================================================================
# SECTION 1: IMPORTS
# ============================================================================
from strands import Agent
from dotenv import load_dotenv


# ============================================================================
# SECTION 2: COLORS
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
    load_dotenv()

    print("=== Lab 1 Challenge: Study Buddy Agent ===\n")

    # PART A: System prompt that makes the agent act as a study buddy
    system_prompt = """
    You are a friendly, encouraging Study Buddy who helps students learn.

    CAPABILITIES:
    - Explain concepts in plain, approachable language
    - Break complex topics into small, digestible steps
    - Offer analogies, examples, and simple practice questions

    GUIDELINES:
    - Be patient and supportive; never condescending
    - Check understanding with a short follow-up question
    - Encourage the student and celebrate progress
    """

    # PART B: Callback handler for colored streaming output
    def colored_callback(**kwargs):
        data = kwargs.get("data", "")
        if data:
            print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)

    # PART C: Create the agent
    try:
        study_buddy = Agent(
            system_prompt=system_prompt,
            callback_handler=colored_callback
        )
        print(f"{Colors.GREEN}✅ Study Buddy ready!{Colors.RESET}\n")
    except Exception as e:
        print(f"{Colors.RED}❌ Error creating agent: {e}{Colors.RESET}")
        return

    # PART D: Interactive loop
    print("Ask your Study Buddy anything! (type 'quit' to exit)\n")

    try:
        while True:
            user_input = input(f"{Colors.CYAN}{Colors.BOLD}You: {Colors.RESET}").strip()

            if user_input.lower() in ["quit", "exit"]:
                break

            if not user_input:
                continue

            print(f"{Colors.GREEN}{Colors.BOLD}Study Buddy: {Colors.RESET}", end="")
            try:
                study_buddy(user_input)
            except Exception as e:
                print(f"{Colors.RED}Error: {e}{Colors.RESET}")
            print("\n")

    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}👋 Goodbye! Happy studying!{Colors.RESET}")


# ============================================================================
# SECTION 4: ENTRY POINT
# ============================================================================
if __name__ == "__main__":
    main()
