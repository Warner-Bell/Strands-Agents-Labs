#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                LAB 4 CHALLENGE: Build Custom Tools                           ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  OBJECTIVE: Create a "Unit Converter" agent with custom conversion tools     ║
║                                                                              ║
║  SKILLS TESTED:                                                              ║
║  - Creating custom tools with the @tool decorator                            ║
║  - Writing proper docstrings for tool discovery                              ║
║  - Returning structured data from tools                                      ║
║  - Integrating multiple tools into an agent                                  ║
║                                                                              ║
║  INSTRUCTIONS:                                                               ║
║  1. Replace all _____ blanks with the correct code                           ║
║  2. Follow the hints provided in comments                                    ║
║  3. Run the file to test your solution                                       ║
║  4. Compare with temperature_converter.py if you get stuck                   ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

# ============================================================================
# SECTION 1: IMPORTS
# ============================================================================
# TODO: Import Agent and the tool decorator from strands
# HINT: from strands import Agent, tool
from strands import Agent, _____

from dotenv import load_dotenv

class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

# ============================================================================
# SECTION 2: CUSTOM TOOL DEFINITIONS
# ============================================================================

# ========================================================================
# CHALLENGE PART A: Create a Miles to Kilometers Converter
# ========================================================================
# TODO: Add the @tool decorator to register this as an agent tool
# HINT: The decorator goes on the line above the function definition
_____
def miles_to_kilometers(miles: float) -> dict:
    """
    Convert distance from miles to kilometers.
    
    Args:
        miles: Distance in miles
        
    Returns:
        Dictionary with conversion result and context
    """
    # TODO: Implement the conversion formula
    # HINT: 1 mile = 1.60934 kilometers
    kilometers = miles * _____
    
    # TODO: Add context based on the distance
    # HINT: Categorize as "walking distance", "short drive", "road trip", etc.
    if kilometers < 2:
        context = "_____"
    elif kilometers < 20:
        context = "_____"
    elif kilometers < 100:
        context = "_____"
    else:
        context = "_____"
    
    # TODO: Return a structured dictionary with the results
    # HINT: Include kilometers, miles, context, and a calculation string
    return {
        "_____": round(kilometers, 2),
        "_____": miles,
        "_____": context,
        "calculation": f"{miles} miles = {round(kilometers, 2)} km"
    }

# ========================================================================
# CHALLENGE PART B: Create a Kilometers to Miles Converter
# ========================================================================
# TODO: Create the reverse conversion tool
# HINT: Follow the same pattern as above, but reverse the formula

_____  # Add decorator here
def kilometers_to_miles(kilometers: float) -> dict:
    """
    Convert distance from kilometers to miles.
    
    Args:
        kilometers: Distance in kilometers
        
    Returns:
        Dictionary with conversion result and context
    """
    # TODO: Implement the conversion (1 km = 0.621371 miles)
    miles = kilometers * _____
    
    # Add context
    if miles < 1:
        context = "Less than a mile - easy walk!"
    elif miles < 10:
        context = "Short distance"
    elif miles < 50:
        context = "Medium distance drive"
    else:
        context = "Long distance journey"
    
    return {
        "miles": round(miles, 2),
        "kilometers": kilometers,
        "context": context,
        "calculation": f"{kilometers} km = {round(miles, 2)} miles"
    }

# ========================================================================
# CHALLENGE PART C: Create a Pounds to Kilograms Converter
# ========================================================================
# TODO: Create a weight conversion tool from scratch
# HINT: 1 pound = 0.453592 kilograms

_____  # Add decorator
def pounds_to_kilograms(pounds: float) -> dict:
    """
    _____  # Write a docstring describing the function
    
    Args:
        pounds: _____
        
    Returns:
        _____
    """
    # TODO: Implement the conversion
    kilograms = pounds * _____
    
    # TODO: Add context (e.g., "lightweight", "average", "heavy")
    if kilograms < 5:
        context = "_____"
    elif kilograms < 20:
        context = "_____"
    elif kilograms < 50:
        context = "_____"
    else:
        context = "_____"
    
    return {
        "kilograms": round(kilograms, 2),
        "pounds": pounds,
        "context": context,
        "calculation": f"{pounds} lbs = {round(kilograms, 2)} kg"
    }

# ========================================================================
# CHALLENGE PART D: Create a Kilograms to Pounds Converter
# ========================================================================
# TODO: Create the reverse weight conversion tool
# HINT: 1 kilogram = 2.20462 pounds

_____  # Add decorator
def kilograms_to_pounds(_____: float) -> dict:  # Add parameter
    """
    Convert weight from kilograms to pounds.
    
    Args:
        kilograms: Weight in kilograms
        
    Returns:
        Dictionary with conversion result
    """
    pounds = _____ * 2.20462  # Use the parameter
    
    return {
        "pounds": round(pounds, 2),
        "kilograms": kilograms,
        "calculation": f"{kilograms} kg = {round(pounds, 2)} lbs"
    }

# ============================================================================
# SECTION 3: MAIN FUNCTION
# ============================================================================
def main():
    load_dotenv()
    
    print("=== Lab 4 Challenge: Unit Converter Agent ===\n")
    
    # ========================================================================
    # CHALLENGE PART E: Create the System Prompt
    # ========================================================================
    # TODO: Write a system prompt for a unit conversion assistant
    system_prompt = """
    You are a _____
    
    CAPABILITIES:
    - Convert between _____ and _____
    - Convert between _____ and _____
    - Provide context about the measurements
    
    INSTRUCTIONS:
    - Always show the conversion calculation
    - Provide helpful context about the measurement
    - Use the appropriate tool for each conversion
    """
    
    def colored_callback(**kwargs):
        data = kwargs.get("data", "")
        if data:
            print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)
    
    # ========================================================================
    # CHALLENGE PART F: Create the Agent with Tools
    # ========================================================================
    # TODO: Create an agent with all four conversion tools
    # HINT: Pass tools as a list: tools=[tool1, tool2, tool3, tool4]
    
    print("Creating unit converter agent...")
    converter_agent = Agent(
        system_prompt=system_prompt,
        tools=[_____, _____, _____, _____],
        callback_handler=colored_callback
    )
    print("✅ Unit converter ready!\n")
    
    # ========================================================================
    # CHALLENGE PART G: Test Your Tools
    # ========================================================================
    # TODO: Write test queries that exercise each of your tools
    test_queries = [
        "_____",  # Test miles to km
        "_____",  # Test km to miles
        "_____",  # Test pounds to kg
        "_____",  # Test kg to pounds
    ]
    
    print("=== Testing Conversion Tools ===\n")
    
    for i, query in enumerate(test_queries, 1):
        print(f"{Colors.CYAN}Test {i}: {query}{Colors.RESET}")
        print("-" * 50)
        try:
            print(f"{Colors.GREEN}Response: ", end="")
            converter_agent(query)
            print(f"{Colors.RESET}\n")
        except Exception as e:
            print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")
    
    # ========================================================================
    # BONUS: Interactive Mode
    # ========================================================================
    print("\n=== Interactive Mode ===")
    print("Ask for any unit conversion (type 'quit' to exit):\n")
    
    try:
        while True:
            user_query = input(f"{Colors.CYAN}{Colors.BOLD}Convert: {Colors.RESET}").strip()
            if user_query.lower() in ['quit', 'exit']:
                break
            if user_query:
                try:
                    print(f"\n{Colors.GREEN}📏 ", end="")
                    converter_agent(user_query)
                    print(f"{Colors.RESET}\n")
                except Exception as e:
                    print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}👋 Goodbye!{Colors.RESET}")

    # ========================================================================
    # REFLECTION QUESTIONS
    # ========================================================================
    """
    Q1: Why is the docstring important for custom tools?
    A1: _____
    
    Q2: What happens if you don't add the @tool decorator?
    A2: _____
    
    Q3: Why return a dictionary instead of just the converted value?
    A3: _____
    
    Q4: How does the agent decide which tool to use?
    A4: _____
    """

if __name__ == "__main__":
    main()
