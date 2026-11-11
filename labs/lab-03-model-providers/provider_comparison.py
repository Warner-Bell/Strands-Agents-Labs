#!/usr/bin/env python3
# Shebang above - allows direct execution on Unix systems
"""
Lab 3: Provider Comparison                                  # Module docstring - describes file purpose
Compare responses from different model providers.
"""

from strands import Agent                                   # Import Agent class - core Strands framework component
from strands.models import BedrockModel                     # Import BedrockModel - AWS Bedrock provider
from dotenv import load_dotenv                              # Import load_dotenv - loads .env file variables
import time                                                 # Import time module - for response timing measurements

# ANSI color codes for terminal output
class Colors:
    CYAN = '\033[96m'       # User query color
    GREEN = '\033[92m'      # Agent response color
    YELLOW = '\033[93m'     # Warning/info color
    RED = '\033[91m'        # Error color
    BOLD = '\033[1m'        # Bold text
    RESET = '\033[0m'       # Reset to default

def create_providers():
    """Create agents with different Bedrock models for comparison"""
    providers = {}
    
    # Custom callback for colored streaming
    def colored_callback(**kwargs):
        data = kwargs.get("data", "")
        if data:
            print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)
    
    # Claude Sonnet 4.6 (default, most capable - as of the 2026 SDK this is
    # the current flagship Bedrock model and the SDK's own default; older
    # examples referenced "claude-3-7-sonnet" and "claude-sonnet-4-5", which
    # have since been superseded / moved to Legacy)
    try:
        sonnet_model = BedrockModel(
            model_id="global.anthropic.claude-sonnet-4-6",
            temperature=0.3
        )
        providers["Claude Sonnet 4.6"] = Agent(model=sonnet_model, callback_handler=colored_callback)
    except Exception as e:
        print(f"⚠️  Claude Sonnet unavailable: {e}")
    
    # Claude Haiku 4.5 (faster, cheaper - supersedes claude-3-5-haiku)
    try:
        haiku_model = BedrockModel(
            model_id="us.anthropic.claude-haiku-4-5-20251001-v1:0",
            temperature=0.3
        )
        providers["Claude Haiku 4.5"] = Agent(model=haiku_model, callback_handler=colored_callback)
    except Exception as e:
        print(f"⚠️  Claude Haiku unavailable: {e}")
    
    # Amazon Nova Micro (fastest, cheapest)
    try:
        nova_model = BedrockModel(
            model_id="amazon.nova-micro-v1:0",
            temperature=0.3
        )
        providers["Amazon Nova Micro"] = Agent(model=nova_model, callback_handler=colored_callback)
    except Exception as e:
        print(f"⚠️  Nova Micro unavailable: {e}")
    
    return providers

def main():                                                 # Main function - entry point for script logic
    load_dotenv()                                           # Reads .env file and sets environment variables
    
    print("=== Lab 3: Bedrock Model Comparison ===\n")
    
    # Create providers
    print("Setting up providers...")                        # Status message - indicates provider setup starting
    providers = create_providers()                          # Call helper function - creates all available providers
    
    if not providers:                                       # Check if any providers available
        print("❌ No providers available. Check your configuration.")  # Error message - no providers configured
        return                                              # Early exit - can't continue without providers
    
    print(f"✅ Available providers: {', '.join(providers.keys())}\n")  # Success message - lists available providers
    
    # Test query
    query = "Explain the concept of machine learning in exactly 2 sentences."  # Test prompt - same query for all providers
    print(f"{Colors.CYAN}Test Query: {query}{Colors.RESET}\n")  # Cyan query
    print("=" * 70)                                         # Visual separator - 70 equals signs
    
    # Compare responses
    for name, agent in providers.items():                   # Loop through providers - name is key, agent is value
        print(f"\n{Colors.YELLOW}{name.upper()} RESPONSE:{Colors.RESET}")  # Yellow header
        print("-" * 30)                                     # Visual separator - 30 dashes
        
        start_time = time.time()                            # Record start time - for response timing
        try:
            agent(query)  # Callback handles colored streaming
            end_time = time.time()
            print()  # Newline after streaming
            print(f"\n⏱️  Response time: {end_time - start_time:.2f} seconds")  # Display timing - formatted to 2 decimals
            
        except Exception as e:                              # Catch any exception - handles failures gracefully
            print(f"❌ Error: {e}")                          # Display error message
    
    print("\n" + "=" * 70)
    print("BEDROCK MODEL COMPARISON:")
    print("-" * 30)
    print("Claude Sonnet 4.6:")
    print("  ✅ Most capable, best reasoning")
    print("  ✅ Strong agentic/coding performance, extended thinking support")
    print("  💰 Higher cost per token")
    print()
    print("Claude Haiku 4.5:")
    print("  ✅ Fast responses")
    print("  ✅ Good for simple tasks, strong coding for its size")
    print("  💰 Lower cost than Sonnet")
    print()
    print("Amazon Nova Micro:")
    print("  ✅ Fastest response time")
    print("  ✅ Lowest cost")
    print("  ⚠️  Less capable for complex tasks")

if __name__ == "__main__":                                  # Guard clause - only runs when executed directly
    main()                                                  # Execute main function
