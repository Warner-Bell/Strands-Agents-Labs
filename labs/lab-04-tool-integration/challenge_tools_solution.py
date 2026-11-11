#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║            LAB 4 CHALLENGE SOLUTION: Build Custom Tools                      ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  This is the completed solution for reference.                               ║
║  Try to complete challenge_tools.py on your own first!                       ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

from strands import Agent, tool
from dotenv import load_dotenv

class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

# ============================================================================
# CUSTOM TOOL DEFINITIONS
# ============================================================================

@tool
def miles_to_kilometers(miles: float) -> dict:
    """
    Convert distance from miles to kilometers.
    
    Args:
        miles: Distance in miles
        
    Returns:
        Dictionary with conversion result and context
    """
    kilometers = miles * 1.60934
    
    if kilometers < 2:
        context = "walking distance"
    elif kilometers < 20:
        context = "short drive"
    elif kilometers < 100:
        context = "road trip"
    else:
        context = "long journey"
    
    return {
        "kilometers": round(kilometers, 2),
        "miles": miles,
        "context": context,
        "calculation": f"{miles} miles = {round(kilometers, 2)} km"
    }


@tool
def kilometers_to_miles(kilometers: float) -> dict:
    """
    Convert distance from kilometers to miles.
    
    Args:
        kilometers: Distance in kilometers
        
    Returns:
        Dictionary with conversion result and context
    """
    miles = kilometers * 0.621371
    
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


@tool
def pounds_to_kilograms(pounds: float) -> dict:
    """
    Convert weight from pounds to kilograms.
    
    Args:
        pounds: Weight in pounds
        
    Returns:
        Dictionary with conversion result and context
    """
    kilograms = pounds * 0.453592
    
    if kilograms < 5:
        context = "lightweight"
    elif kilograms < 20:
        context = "average weight"
    elif kilograms < 50:
        context = "moderately heavy"
    else:
        context = "heavy"
    
    return {
        "kilograms": round(kilograms, 2),
        "pounds": pounds,
        "context": context,
        "calculation": f"{pounds} lbs = {round(kilograms, 2)} kg"
    }


@tool
def kilograms_to_pounds(kilograms: float) -> dict:
    """
    Convert weight from kilograms to pounds.
    
    Args:
        kilograms: Weight in kilograms
        
    Returns:
        Dictionary with conversion result
    """
    pounds = kilograms * 2.20462
    
    return {
        "pounds": round(pounds, 2),
        "kilograms": kilograms,
        "calculation": f"{kilograms} kg = {round(pounds, 2)} lbs"
    }


def main():
    load_dotenv()
    
    print("=== Lab 4 Challenge Solution: Unit Converter Agent ===\n")
    
    system_prompt = """
    You are a helpful unit conversion assistant.
    
    CAPABILITIES:
    - Convert between miles and kilometers
    - Convert between pounds and kilograms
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
    
    print("Creating unit converter agent...")
    converter_agent = Agent(
        system_prompt=system_prompt,
        tools=[miles_to_kilometers, kilometers_to_miles, pounds_to_kilograms, kilograms_to_pounds],
        callback_handler=colored_callback
    )
    print("✅ Unit converter ready!\n")
    
    test_queries = [
        "Convert 10 miles to kilometers",
        "How many miles is 50 kilometers?",
        "Convert 150 pounds to kilograms",
        "What is 75 kg in pounds?",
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


if __name__ == "__main__":
    main()
