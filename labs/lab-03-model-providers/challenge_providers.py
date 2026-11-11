#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║              LAB 3 CHALLENGE: Configure Multiple Model Providers             ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  OBJECTIVE: Create agents using different model providers and compare them   ║
║                                                                              ║
║  SKILLS TESTED:                                                              ║
║  - Configuring BedrockModel for AWS Bedrock                                  ║
║  - Configuring AnthropicModel for direct Anthropic API                       ║
║  - Understanding model parameters (temperature, max_tokens)                  ║
║  - Comparing responses across different models                               ║
║                                                                              ║
║  PREREQUISITES:                                                              ║
║  - AWS credentials configured (for Bedrock)                                  ║
║  - ANTHROPIC_API_KEY in .env (for direct Anthropic)                          ║
║                                                                              ║
║  INSTRUCTIONS:                                                               ║
║  1. Replace all _____ blanks with the correct code                           ║
║  2. Follow the hints provided in comments                                    ║
║  3. Run the file to test your solution                                       ║
║  4. Compare with provider_comparison.py if you get stuck                     ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

# ============================================================================
# SECTION 1: IMPORTS
# ============================================================================
from strands import Agent
from dotenv import load_dotenv

# TODO: Import BedrockModel for AWS Bedrock integration
# HINT: It's in the strands.models module
from strands.models import _____

# TODO: Import AnthropicModel for direct Anthropic API access
# HINT: It's also in the strands.models module
from strands.models import _____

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
    
    # ========================================================================
    # CHALLENGE PART A: Configure a Bedrock Model
    # ========================================================================
    # TODO: Create a BedrockModel instance
    #
    # AVAILABLE BEDROCK MODELS:
    # - "global.anthropic.claude-sonnet-4-6"  (balanced)
    # - "us.anthropic.claude-haiku-4-5-20251001-v1:0"   (fast, cheap)
    # - "amazon.titan-text-express-v1"             (Amazon's model)
    #
    # PARAMETERS TO CONFIGURE:
    # - model_id: The model identifier string
    # - max_tokens: Maximum tokens in response (e.g., 1024)
    # - temperature: Creativity level 0.0-1.0 (e.g., 0.7)
    #
    # HINT: BedrockModel(model_id="...", max_tokens=..., temperature=...)
    
    print("Configuring Bedrock model...")
    bedrock_model = _____(
        model_id="_____",
        max_tokens=_____,
        temperature=_____
    )
    
    # TODO: Create an agent using the Bedrock model
    # HINT: Pass the model object via the model parameter of Agent()
    bedrock_agent = Agent(
        model=_____,
        callback_handler=colored_callback
    )
    print("✅ Bedrock agent ready!\n")
    
    # ========================================================================
    # CHALLENGE PART B: Configure a Direct Anthropic Model
    # ========================================================================
    # TODO: Create an AnthropicModel instance for direct API access
    #
    # AVAILABLE ANTHROPIC MODELS:
    # - "claude-3-5-sonnet-20241022"  (latest, most capable)
    # - "claude-3-sonnet-20240229"    (balanced)
    # - "claude-3-haiku-20240307"     (fast)
    #
    # CONFIGURATION STRUCTURE:
    # AnthropicModel(
    #     client_args={"api_key": "your-key"},  # or use env var
    #     model_id="model-name",
    #     max_tokens=1024,
    #     params={"temperature": 0.7}
    # )
    #
    # HINT: You can use os.getenv("ANTHROPIC_API_KEY") for the API key
    
    import os
    
    print("Configuring direct Anthropic model...")
    
    # TODO: Get the API key from environment
    api_key = os.getenv("_____")
    
    if api_key:
        anthropic_model = _____(
            client_args={"api_key": _____},
            model_id="_____",
            max_tokens=_____,
            params={"temperature": _____}
        )
        
        # TODO: Create an agent using the Anthropic model
        anthropic_agent = Agent(
            model_id=_____,
            callback_handler=colored_callback
        )
        print("✅ Anthropic agent ready!\n")
    else:
        print(f"{Colors.YELLOW}⚠️  ANTHROPIC_API_KEY not found, skipping direct Anthropic{Colors.RESET}\n")
        anthropic_agent = None
    
    # ========================================================================
    # CHALLENGE PART C: Compare Model Responses
    # ========================================================================
    # TODO: Write a test prompt that will show differences between models
    # HINT: Creative tasks show more variation than factual questions
    
    test_prompt = "_____"
    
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
    
    # ========================================================================
    # CHALLENGE PART D: Experiment with Temperature
    # ========================================================================
    """
    EXPERIMENT: Try different temperature values and observe the differences
    
    Temperature controls randomness/creativity:
    - 0.0 = Deterministic, same response every time
    - 0.5 = Balanced
    - 1.0 = Maximum creativity/randomness
    
    TODO: After completing the challenge, try:
    1. Set temperature to 0.0 and run the same prompt 3 times
    2. Set temperature to 1.0 and run the same prompt 3 times
    3. Note the differences in responses
    
    Your observations:
    _____
    """
    
    # ========================================================================
    # REFLECTION QUESTIONS
    # ========================================================================
    """
    Q1: What's the difference between using Bedrock vs direct Anthropic API?
    A1: _____
    
    Q2: When would you choose a smaller/faster model like Haiku?
    A2: _____
    
    Q3: How does temperature affect the responses you received?
    A3: _____
    
    Q4: What are the cost implications of different model choices?
    A4: _____
    """

if __name__ == "__main__":
    main()
