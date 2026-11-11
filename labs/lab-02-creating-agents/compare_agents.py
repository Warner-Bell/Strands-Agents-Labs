#!/usr/bin/env python3
# Shebang above - allows direct execution on Unix systems
"""
Lab 2: Agent Comparison                                     # Module docstring - describes file purpose
Compare responses between generic and specialized agents.
"""

from strands import Agent                                   # Import Agent class - core Strands framework component
from dotenv import load_dotenv                              # Import load_dotenv - loads .env file variables into environment

# ANSI color codes for terminal output
class Colors:
    CYAN = '\033[96m'       # User query color
    GREEN = '\033[92m'      # Agent response color
    YELLOW = '\033[93m'     # Warning/info color
    RED = '\033[91m'        # Error color
    BOLD = '\033[1m'        # Bold text
    RESET = '\033[0m'       # Reset to default

def main():                                                 # Main function - entry point for script logic
    load_dotenv()                                           # Reads .env file and sets environment variables (AWS credentials, etc.)
    
    print("=== Lab 2: Agent Comparison ===\n")              # Print header - visual separator for output
    
    # Custom callback handler for colored streaming output
    def colored_callback(**kwargs):
        data = kwargs.get("data", "")
        if data:
            print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)
    
    # Create generic agent with colored streaming
    generic_agent = Agent(callback_handler=colored_callback)
    
    # Create specialized AI/AIOps expert
    ai_expert_prompt = """                                 
    You are a senior Agentic AI and AIOps expert with 10+ years of experience.
    Provide exactly 3 specific recommendations or insights per query.
    Include technical details and practical implementation guidance.
    Reference real-world patterns and tools.
    """
    ai_expert = Agent(system_prompt=ai_expert_prompt, callback_handler=colored_callback)
    
    # Test query
    test_query = "How should I design a monitoring system for a multi-agent AI application?"  # Sample query - tests both agents with same input
    
    print(f"{Colors.CYAN}{Colors.BOLD}Test Query: {test_query}{Colors.RESET}\n")
    
    # ==================== GENERIC AGENT ====================
    print("\n" + "=" * 70)
    print(f"{Colors.YELLOW}{Colors.BOLD}  GENERIC AGENT RESPONSE (no system prompt){Colors.RESET}")
    print("=" * 70)
    try:
        generic_agent(test_query)  # Callback handles colored output
        print()  # Newline after streaming completes
    except Exception as e:
        print(f"{Colors.RED}Error: {e}{Colors.RESET}")
    
    # Visual break between agents
    print("\n")
    print("*" * 70)
    print("*" * 70)
    print("\n")
    
    # ==================== SPECIALIZED AGENT ====================
    print("=" * 70)
    print(f"{Colors.YELLOW}{Colors.BOLD}  SPECIALIZED AI/AIOPS EXPERT RESPONSE (with system prompt){Colors.RESET}")
    print("=" * 70)
    try:
        ai_expert(test_query)  # Callback handles colored output
        print()  # Newline after streaming completes
    except Exception as e:
        print(f"{Colors.RED}Error: {e}{Colors.RESET}")
    
    print("\n" + "=" * 70)
    print("COMPARISON ANALYSIS:")                           # Section header - analysis of differences
    print("-" * 20)                                         # Visual separator - 20 dashes
    print("Generic Agent:")                                 # Generic agent characteristics header
    print("- Provides general advice")                      # Characteristic 1 - broad responses
    print("- May lack specific expertise")                  # Characteristic 2 - no domain focus
    print("- Broader but less focused response")            # Characteristic 3 - generalist approach
    print()                                                 # Empty line for spacing
    print("Specialized Agent:")                             # Specialized agent characteristics header
    print("- Focused on AI/AIOps expertise")                # Characteristic 1 - domain-specific knowledge
    print("- Structured response format (3 recommendations)")  # Characteristic 2 - follows prompt instructions
    print("- Technical implementation details")             # Characteristic 3 - practical guidance
    print("- References real-world tools and patterns")     # Characteristic 4 - actionable output

if __name__ == "__main__":                                  # Guard clause - only runs when executed directly (not imported)
    main()                                                  # Execute main function
