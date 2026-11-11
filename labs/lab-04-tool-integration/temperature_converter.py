#!/usr/bin/env python3
# Shebang above - allows direct execution on Unix systems
"""
Lab 4: Custom Python Tools                                  # Module docstring - describes file purpose
Demonstrates creating and using custom Python tools.
"""

from strands import Agent, tool                             # Import Agent class and tool decorator from strands
from strands_tools import http_request                      # Import http_request tool - built-in HTTP request capability
from dotenv import load_dotenv                              # Import load_dotenv - loads .env file variables

# ANSI color codes for terminal output
class Colors:
    CYAN = '\033[96m'       # User query color
    GREEN = '\033[92m'      # Agent response color
    YELLOW = '\033[93m'     # Warning/info color
    RED = '\033[91m'        # Error color
    BOLD = '\033[1m'        # Bold text
    RESET = '\033[0m'       # Reset to default

# Custom tool definitions
@tool                                                       # Tool decorator - registers function as agent-callable tool
def fahrenheit_to_celsius(fahrenheit: float) -> dict:       # Function signature - typed parameters enable agent understanding
    """
    Convert temperature from Fahrenheit to Celsius.
    
    Args:
        fahrenheit: Temperature in Fahrenheit degrees
        
    Returns:
        Dictionary with conversion result and context
    """                                                     # Docstring - agent uses this to understand when/how to call tool
    celsius = (fahrenheit - 32) * 5/9                       # Conversion formula - standard F to C calculation
    
    # Add context about the temperature
    if celsius < 0:                                         # Temperature range check - below freezing
        context = "Below freezing - very cold!"             # Context string - human-readable interpretation
    elif celsius < 10:                                      # Temperature range check - cold
        context = "Cold weather - bundle up!"
    elif celsius < 20:                                      # Temperature range check - cool
        context = "Cool weather - light jacket recommended"
    elif celsius < 30:                                      # Temperature range check - pleasant
        context = "Pleasant temperature"
    else:                                                   # Temperature range check - hot
        context = "Hot weather - stay hydrated!"
    
    return {                                                # Return dict - structured data for agent to process
        "celsius": round(celsius, 2),                       # Converted value - rounded to 2 decimal places
        "fahrenheit": fahrenheit,                           # Original value - preserved for reference
        "context": context,                                 # Context string - temperature interpretation
        "calculation": f"{fahrenheit}°F = {round(celsius, 2)}°C"  # Calculation string - shows conversion formula
    }

@tool                                                       # Tool decorator - registers function as agent-callable tool
def celsius_to_fahrenheit(celsius: float) -> dict:          # Function signature - typed parameters enable agent understanding
    """
    Convert temperature from Celsius to Fahrenheit.
    
    Args:
        celsius: Temperature in Celsius degrees
        
    Returns:
        Dictionary with conversion result and context
    """                                                     # Docstring - agent uses this to understand when/how to call tool
    fahrenheit = (celsius * 9/5) + 32                       # Conversion formula - standard C to F calculation
    
    # Add context
    if fahrenheit < 32:                                     # Temperature range check - below freezing
        context = "Below freezing - ice weather!"           # Context string - human-readable interpretation
    elif fahrenheit < 50:                                   # Temperature range check - cold
        context = "Cold - winter clothing needed"
    elif fahrenheit < 70:                                   # Temperature range check - cool
        context = "Cool - light layers recommended"
    elif fahrenheit < 85:                                   # Temperature range check - pleasant
        context = "Pleasant temperature"
    else:                                                   # Temperature range check - hot
        context = "Hot - summer weather!"
    
    return {                                                # Return dict - structured data for agent to process
        "fahrenheit": round(fahrenheit, 2),                 # Converted value - rounded to 2 decimal places
        "celsius": celsius,                                 # Original value - preserved for reference
        "context": context,                                 # Context string - temperature interpretation
        "calculation": f"{celsius}°C = {round(fahrenheit, 2)}°F"  # Calculation string - shows conversion formula
    }

@tool                                                       # Tool decorator - registers function as agent-callable tool
def temperature_comparison(temp1: float, temp2: float, scale: str = "celsius") -> dict:  # Function with default parameter
    """
    Compare two temperatures and provide analysis.
    
    Args:
        temp1: First temperature
        temp2: Second temperature
        scale: Temperature scale ("celsius" or "fahrenheit")
        
    Returns:
        Dictionary with comparison analysis
    """                                                     # Docstring - agent uses this to understand when/how to call tool
    difference = abs(temp1 - temp2)                         # Calculate absolute difference - always positive
    warmer = temp1 if temp1 > temp2 else temp2              # Determine warmer temp - ternary comparison
    cooler = temp1 if temp1 < temp2 else temp2              # Determine cooler temp - ternary comparison
    
    if difference < 1:                                      # Difference range check - nearly same
        comparison = "nearly identical"                     # Comparison string - describes relationship
    elif difference < 5:                                    # Difference range check - small difference
        comparison = "slightly different"
    elif difference < 10:                                   # Difference range check - moderate difference
        comparison = "moderately different"
    else:                                                   # Difference range check - large difference
        comparison = "significantly different"
    
    return {                                                # Return dict - structured comparison data
        "temp1": temp1,                                     # First temperature - preserved for reference
        "temp2": temp2,                                     # Second temperature - preserved for reference
        "scale": scale,                                     # Scale used - celsius or fahrenheit
        "difference": round(difference, 2),                 # Absolute difference - rounded to 2 decimals
        "warmer": warmer,                                   # Warmer temperature value
        "cooler": cooler,                                   # Cooler temperature value
        "comparison": comparison,                           # Comparison category string
        "analysis": f"The temperatures are {comparison} with a difference of {difference}°{scale[0].upper()}"  # Full analysis string
    }

def main():                                                 # Main function - entry point for script logic
    load_dotenv()                                           # Reads .env file and sets environment variables
    
    print("=== Lab 4: Custom Python Tools ===\n")           # Print header - visual separator for output
    
    # Create agent with custom temperature tools
    system_prompt = """
    You are a temperature conversion and analysis assistant.
    
    CAPABILITIES:
    - Convert between Fahrenheit and Celsius
    - Provide context about temperature ranges
    - Compare temperatures and analyze differences
    - Get weather data from external sources
    
    INSTRUCTIONS:
    - Always show the conversion calculation
    - Provide context about what the temperature means
    - Use appropriate tools for the user's request
    - Be helpful and educational in your responses
    """                                                     # System prompt - defines agent behavior and capabilities
    
    # Custom callback for colored streaming output
    def colored_callback(**kwargs):
        data = kwargs.get("data", "")
        if data:
            print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)
    
    print("Creating temperature assistant with custom tools...")
    temp_agent = Agent(
        system_prompt=system_prompt,
        tools=[fahrenheit_to_celsius, celsius_to_fahrenheit, temperature_comparison, http_request],
        callback_handler=colored_callback
    )
    print("✅ Temperature assistant ready!\n")
    
    # Test custom tools
    test_queries = [                                        # List of test prompts - exercises different tools
        "Convert 98.6°F to Celsius",                        # Query 1 - tests fahrenheit_to_celsius tool
        "What is 0°C in Fahrenheit?",                       # Query 2 - tests celsius_to_fahrenheit tool
        "Is 25°C hot or cold?",                             # Query 3 - tests contextual understanding
        "Compare 20°C and 68°F - which is warmer?",         # Query 4 - tests temperature_comparison tool
        "Get the current temperature in New York and convert it to Celsius"  # Query 5 - tests http_request tool
    ]
    
    print("=== Testing Custom Tools ===\n")                 # Section header - indicates testing phase
    
    for i, query in enumerate(test_queries, 1):             # Loop through queries - enumerate provides 1-based index
        print(f"{Colors.CYAN}Test {i}: {query}{Colors.RESET}")  # Cyan query
        print("-" * 50)                                     # Visual separator - 50 dashes for readability
        
        try:
            print(f"{Colors.GREEN}Response: ", end="")
            temp_agent(query)  # Callback handles colored streaming
            print(f"{Colors.RESET}\n")
            
        except Exception as e:                              # Catch any exception - handles failures gracefully
            print(f"❌ Error: {e}\n")                        # Display error message
    
    print("=== Tool Analysis ===")                          # Section header - tool benefits summary
    print("Custom tools provide:")                          # Benefits header
    print("✅ Specific business logic")                     # Benefit 1 - custom functionality
    print("✅ Structured return data")                      # Benefit 2 - predictable output format
    print("✅ Error handling")                              # Benefit 3 - graceful failure handling
    print("✅ Contextual information")                      # Benefit 4 - enriched responses
    print("✅ Integration with other tools")                # Benefit 5 - composable with built-in tools
    
    print("\n=== Interactive Mode ===")                     # Section header - indicates interactive session
    print("Ask temperature questions (type 'quit' to exit):\n")  # User instruction - how to use and exit
    
    try:
        while True:                                         # Infinite loop - runs until user exits
            user_query = input(f"{Colors.CYAN}{Colors.BOLD}Temperature query: {Colors.RESET}").strip()  # Cyan prompt
            if user_query.lower() in ['quit', 'exit']:      # Exit check - multiple exit keywords supported
                break                                       # Exit loop - ends program
            if user_query:
                try:
                    print(f"\n{Colors.GREEN}🌡️  ", end="")
                    temp_agent(user_query)  # Callback handles colored streaming
                    print(f"{Colors.RESET}\n")
                except Exception as e:                      # Catch any exception - handles failures gracefully
                    print(f"❌ Error: {e}\n")                # Display error message
    except KeyboardInterrupt:                               # Catch Ctrl+C - graceful exit handling
        print(f"\n\n{Colors.YELLOW}👋 Goodbye! Thanks for using Temperature Assistant.{Colors.RESET}")

if __name__ == "__main__":                                  # Guard clause - only runs when executed directly
    main()                                                  # Execute main function
