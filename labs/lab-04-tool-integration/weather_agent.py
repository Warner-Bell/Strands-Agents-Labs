#!/usr/bin/env python3
# Shebang above - allows direct execution on Unix systems
"""
Lab 4: Weather Agent with HTTP Tools                        # Module docstring - describes file purpose
Demonstrates using HTTP request tools for external data.
"""

from strands import Agent                                   # Import Agent class - core Strands framework component
from strands_tools import http_request                      # Import http_request tool - enables HTTP API calls
from dotenv import load_dotenv                              # Import load_dotenv - loads .env file variables

# ANSI color codes for terminal output
class Colors:
    CYAN = '\033[96m'       # User query color
    GREEN = '\033[92m'      # Agent response color
    YELLOW = '\033[93m'     # Warning/info color
    RED = '\033[91m'        # Error color
    BOLD = '\033[1m'        # Bold text
    RESET = '\033[0m'       # Reset to default

def main():                                                 # Main function - entry point for script logic
    load_dotenv()                                           # Reads .env file and sets environment variables
    
    print("=== Lab 4: Weather Agent with HTTP Tools ===\n") # Print header - visual separator for output
    
    # Create weather assistant with HTTP capability
    system_prompt = """
    You are a weather assistant with HTTP capability.
    
    CAPABILITIES:
    - Make HTTP requests to weather APIs
    - Process and display weather forecast data
    - Provide weather information for locations worldwide
    - Always explain weather conditions clearly and provide context
    
    INSTRUCTIONS:
    - Use reliable weather APIs like OpenWeatherMap or WeatherAPI
    - Format responses in a user-friendly way
    - Include temperature, conditions, and any relevant warnings
    - Provide context about what the weather means (hot/cold/pleasant)
    """                                                     # System prompt - defines agent behavior and API usage guidelines
    
    # Custom callback for colored streaming output
    def colored_callback(**kwargs):
        data = kwargs.get("data", "")
        if data:
            print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)
    
    print("Creating weather agent with HTTP tools...")
    weather_agent = Agent(
        system_prompt=system_prompt,
        tools=[http_request],
        callback_handler=colored_callback
    )
    print("✅ Weather agent ready!\n")
    
    # Test weather queries
    weather_queries = [                                     # List of test prompts - exercises HTTP tool with weather APIs
        "What's the current weather in Dallas, Texas?",  # Query 1 - current weather request
        "Give me the weather forecast for DeSoto, TX for the next 3 days",  # Query 2 - forecast request
        "Is it raining in Seattle right now?",                # Query 3 - specific condition check
        "What's the temperature in Miami, Florida?"         # Query 4 - temperature-focused request
    ]
    
    print("=== Testing Weather Queries ===\n")              # Section header - indicates testing phase
    
    for i, query in enumerate(weather_queries, 1):          # Loop through queries - enumerate provides 1-based index
        print(f"{Colors.CYAN}Query {i}: {query}{Colors.RESET}")  # Cyan query
        print("-" * 60)                                     # Visual separator - 60 dashes for readability
        
        try:
            print("🌤️  Fetching weather data...")
            print(f"{Colors.GREEN}Weather Report:\n", end="")
            weather_agent(query)  # Callback handles colored streaming
            print(f"{Colors.RESET}\n")
            
        except Exception as e:                              # Catch any exception - handles failures gracefully
            print(f"❌ Error: {e}")                          # Display error message
            print("💡 The agent will try to find alternative weather sources\n")  # Help text - suggests retry
    
    print("=== What Happened Behind the Scenes ===")        # Section header - explains agentic behavior
    print("1. Agent received your weather query")           # Step 1 - query reception
    print("2. Agent recognized it needed external weather data")  # Step 2 - tool selection decision
    print("3. Agent used http_request tool to call weather APIs")  # Step 3 - tool invocation
    print("4. Agent processed the JSON response")           # Step 4 - response parsing
    print("5. Agent formatted the data into human-readable format")  # Step 5 - output formatting
    print("\nThis demonstrates the 'agentic loop' - the model decides")  # Explanation - agentic behavior
    print("when and how to use tools based on the query context!")  # Explanation - autonomous tool use
    
    print("\n=== Interactive Mode ===")                     # Section header - indicates interactive session
    print("Ask about weather in any city (type 'quit' to exit):\n")  # User instruction - how to use and exit
    
    try:
        while True:                                         # Infinite loop - runs until user exits
            user_query = input(f"{Colors.CYAN}{Colors.BOLD}Weather query: {Colors.RESET}").strip()  # Cyan prompt
            if user_query.lower() in ['quit', 'exit']:      # Exit check - multiple exit keywords supported
                break                                       # Exit loop - ends program
            if user_query:
                try:
                    print(f"\n{Colors.GREEN}🌤️  ", end="")
                    weather_agent(user_query)  # Callback handles colored streaming
                    print(f"{Colors.RESET}\n")
                except Exception as e:                      # Catch any exception - handles failures gracefully
                    print(f"❌ Error: {e}\n")                # Display error message
    except KeyboardInterrupt:                               # Catch Ctrl+C - graceful exit handling
        print(f"\n\n{Colors.YELLOW}👋 Goodbye! Thanks for using Weather Agent.{Colors.RESET}")

if __name__ == "__main__":                                  # Guard clause - only runs when executed directly
    main()                                                  # Execute main function
