#!/usr/bin/env python3
"""
SOLUTION FILE - Lab 3 Challenge: Model Provider Configuration
"""

from strands import Agent
from dotenv import load_dotenv
from strands.models import BedrockModel
from strands.models import AnthropicModel

class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

def main():
    load_dotenv()
    
    print("=== Lab 3 Challenge: Model Provider Configuration ===\n")
    
    def colored_callback(**kwargs):
        data = kwargs.get("data", "")
        if data:
            print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)
    
    # PART A: Configure a Bedrock Model
    print("Configuring Bedrock model...")
    bedrock_model = BedrockModel(
        model_id="us.anthropic.claude-haiku-4-5-20251001-v1:0",
        max_tokens=1024,
        temperature=0.7
    )
    
    bedrock_agent = Agent(
        model=bedrock_model,
        callback_handler=colored_callback
    )
    print("✅ Bedrock agent ready!\n")
    
    # PART B: Configure a Direct Anthropic Model
    import os
    
    print("Configuring direct Anthropic model...")
    
    api_key = os.getenv("ANTHROPIC_API_KEY")
    
    if api_key:
        anthropic_model = AnthropicModel(
            client_args={"api_key": api_key},
            model_id="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            params={"temperature": 0.7}
        )
        
        anthropic_agent = Agent(
            model=anthropic_model,
            callback_handler=colored_callback
        )
        print("✅ Anthropic agent ready!\n")
    else:
        print(f"{Colors.YELLOW}⚠️  ANTHROPIC_API_KEY not found, skipping direct Anthropic{Colors.RESET}\n")
        anthropic_agent = None
    
    # PART C: Compare Model Responses
    test_prompt = "Write a haiku about cloud computing"
    
    print(f"{Colors.CYAN}Test Prompt: {test_prompt}{Colors.RESET}\n")
    print("=" * 70)
    
    # Test Bedrock model
    print(f"{Colors.YELLOW}  BEDROCK MODEL RESPONSE{Colors.RESET}")
    print("=" * 70)
    try:
        bedrock_agent(test_prompt)
        print("\n")
    except Exception as e:
        print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")
    
    # Test Anthropic model (if available)
    if anthropic_agent:
        print("=" * 70)
        print(f"{Colors.YELLOW}  DIRECT ANTHROPIC MODEL RESPONSE{Colors.RESET}")
        print("=" * 70)
        try:
            anthropic_agent(test_prompt)
            print("\n")
        except Exception as e:
            print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")

if __name__ == "__main__":
    main()
