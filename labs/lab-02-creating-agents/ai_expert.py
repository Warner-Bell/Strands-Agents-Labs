#!/usr/bin/env python3
# Shebang above - allows direct execution on Unix systems
"""
Lab 2: Agentic AI & AIOps Expert Agent                      # Module docstring - describes file purpose
Demonstrates creating a specialized agent with domain expertise.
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
    
    print("=== Lab 2: Agentic AI & AIOps Expert Agent ===\n")        # Print header - visual separator for output
    
    # Define specialized system prompt
    system_prompt = """
    You are a senior Agentic AI and AIOps expert with 10+ years of experience in AI systems and operations.

    EXPERTISE:
    - Agentic AI architecture and design patterns
    - AI agent frameworks and orchestration
    - AIOps implementation and monitoring
    - ML/AI operations and deployment
    - Agent tool integration and workflows

    RESPONSE GUIDELINES:
    - Provide exactly 3 specific recommendations or insights per query
    - Include technical details and practical implementation guidance
    - Consider scalability, security, and operational concerns
    - Use clear, technical language appropriate for engineers
    - Reference real-world patterns and examples

    RESPONSE FORMAT:
    1. **Recommendation/Concept**: Technical explanation and implementation approach
    2. **Recommendation/Concept**: Technical explanation and implementation approach
    3. **Recommendation/Concept**: Technical explanation and implementation approach

    Follow up with: "Would you like me to elaborate on any of these approaches?"
    """                                                     # Multi-line system prompt - defines agent persona, expertise, guidelines, and output format
    
    # Custom callback for colored streaming output
    def colored_callback(**kwargs):
        data = kwargs.get("data", "")
        if data:
            print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)
    
    # Create specialized agent
    print("Creating Agentic AI & AIOps expert...")
    ai_expert = Agent(system_prompt=system_prompt, callback_handler=colored_callback)
    print("✅ AI/AIOps expert ready!\n")
    
    # Test scenarios
    test_scenarios = [                                      # List of test dictionaries - each contains name and query for testing
        {
            "name": "Building multi-agent systems",         # Scenario name - describes test case
            "query": """
            I'm building a customer support system with multiple AI agents.
            - Need to handle 10,000+ requests per day
            - Agents must collaborate and delegate tasks
            - Require observability and monitoring
            - Must integrate with existing CRM and ticketing systems
            - Need to ensure data privacy and compliance
            """                                             # Multi-line query - detailed technical scenario
        },
        {
            "name": "AIOps implementation",                 # Scenario name - operations-focused test case
            "query": "What are the key considerations for implementing AIOps in a cloud-native environment?"  # Simple query - tests concise input handling
        },
        {
            "name": "Agent tool integration",               # Scenario name - integration test case
            "query": "How should I design tool integration for an agentic AI system that needs to access databases, APIs, and cloud services?"  # Architecture-focused query
        }
    ]
    
    for i, scenario in enumerate(test_scenarios, 1):        # Loop through scenarios - enumerate provides 1-based index
        print(f"=== Scenario {i}: {scenario['name']} ===")  # Display scenario header with number and name
        print(f"{Colors.CYAN}Query: {scenario['query']}{Colors.RESET}")  # Cyan query
        print("-" * 60)                                     # Visual separator - 60 dashes for readability
        
        try:
            print(f"{Colors.GREEN}Expert Response:\n", end="")
            ai_expert(scenario['query'])  # Callback handles colored streaming
            print(f"{Colors.RESET}\n")
        except Exception as e:                              # Catch any exception - handles failures gracefully
            print(f"Error: {e}\n")                          # Display error message
    
    print("=== Interactive Mode ===")                       # Section header - indicates interactive session starting
    print("Ask the AI/AIOps expert your own questions (type 'quit' to exit):\n")  # User instruction - how to use and exit
    
    try:
        while True:                                         # Infinite loop - runs until user exits
            user_query = input(f"{Colors.CYAN}{Colors.BOLD}Your question: {Colors.RESET}").strip()  # Cyan prompt
            if user_query.lower() in ['quit', 'exit']:      # Exit check - multiple exit keywords supported
                break                                       # Exit loop - ends program
            if user_query:
                try:
                    print(f"\n{Colors.GREEN}Expert: ", end="")
                    ai_expert(user_query)  # Callback handles colored streaming
                    print(f"{Colors.RESET}\n")
                except Exception as e:                      # Catch any exception - handles failures gracefully
                    print(f"Error: {e}\n")                  # Display error message
    except KeyboardInterrupt:                               # Catch Ctrl+C - graceful exit handling
        print(f"\n\n{Colors.YELLOW}👋 Goodbye! Thanks for consulting with the AI/AIOps expert.{Colors.RESET}")

if __name__ == "__main__":                                  # Guard clause - only runs when executed directly
    main()                                                  # Execute main function
