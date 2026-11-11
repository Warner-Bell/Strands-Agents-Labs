#!/usr/bin/env python3
"""
OpenAI Agent Template - LiteLLM Configuration
============================================

A robust, customizable template for creating Strands agents with OpenAI models
via LiteLLM. Supports OpenAI, Azure OpenAI, and other LiteLLM-compatible providers.

Author: TechStar
Created: 2025-11-15
Based on: OpenAI LiteLLM Tutorial (Lab 2)
"""

import logging
import os
import sys
from datetime import datetime, timezone as tz
from typing import Any, Optional
from zoneinfo import ZoneInfo

import requests
from strands import Agent, tool
from strands.models.litellm import LiteLLMModel

# =============================================================================
# CONFIGURATION SECTION - CUSTOMIZE THESE VALUES
# =============================================================================

# Logging Configuration
# Options: DEBUG, INFO, WARNING, ERROR, CRITICAL
LOG_LEVEL = logging.INFO

# Agent Configuration
AGENT_NAME = "OpenAIAgent"  # Customize: "GPTAssistant", "AzureHelper", "CloudAgent"

# Model Configuration - CUSTOMIZE FOR YOUR PROVIDER
MODEL_PROVIDER = "openai"  # Options: "openai", "azure", "anthropic", "cohere"
MODEL_ID = "gpt-4o-mini"   # Customize based on provider

# Model Parameters
MODEL_PARAMS = {
    "max_tokens": 4000,     # Maximum response length
    "temperature": 0.7,     # Response creativity (0.0-1.0)
    "top_p": 0.9,          # Nucleus sampling parameter
    "stream": True,        # Enable streaming responses
}

# Provider-specific configurations
PROVIDER_CONFIGS = {
    "openai": {
        "model_id": "gpt-4o-mini",
        "env_vars": ["OPENAI_API_KEY"],
        "description": "Direct OpenAI API access"
    },
    "azure": {
        "model_id": "azure/gpt-4o-mini",  # Azure format
        "env_vars": ["AZURE_API_KEY", "AZURE_API_BASE", "AZURE_API_VERSION"],
        "description": "Azure OpenAI Service"
    },
    "anthropic": {
        "model_id": "claude-3-haiku-20240307",
        "env_vars": ["ANTHROPIC_API_KEY"],
        "description": "Anthropic Claude models"
    },
    "cohere": {
        "model_id": "command-r-plus",
        "env_vars": ["COHERE_API_KEY"],
        "description": "Cohere Command models"
    }
}

# System Prompt - CUSTOMIZE THIS FOR YOUR USE CASE
SYSTEM_PROMPT = """You are a helpful AI assistant powered by OpenAI models via LiteLLM.
You have access to real-time information through various tools and can assist with:

- Current time and timezone information
- Weather information for any city
- General knowledge and problem-solving
- Analysis and explanations

Always be helpful, accurate, and provide clear explanations of your actions.
When using tools, explain what you're doing and why.

CUSTOMIZE THIS PROMPT FOR YOUR SPECIFIC USE CASE:
- For Business: "You are a business analyst assistant helping with data analysis..."
- For Education: "You are an educational assistant helping students learn..."
- For Development: "You are a coding assistant helping with software development..."
- For Research: "You are a research assistant helping with information gathering..."
"""

# Interactive Mode Configuration
WELCOME_MESSAGE = f"""
☁️ {AGENT_NAME}: Hello! I'm your cloud-powered AI assistant.
I can help with current information, analysis, and various tasks.
I have access to real-time tools for time and weather information.
Type 'exit', 'quit', or 'bye' to end our conversation.
"""

EXIT_MESSAGE = "Thank you for using the OpenAI assistant! ☁️"

# =============================================================================
# UTILITY TOOLS
# =============================================================================

@tool
def current_time(timezone: str = "UTC") -> str:
    """Get the current time in a specified timezone.
    
    Args:
        timezone (str): Timezone name (e.g., "UTC", "America/New_York", "Europe/London")
        
    Returns:
        str: Current time in ISO format for the specified timezone
    """
    try:
        if timezone.upper() == "UTC":
            timezone_obj: Any = tz.utc
        else:
            timezone_obj = ZoneInfo(timezone)
        
        current_dt = datetime.now(timezone_obj)
        
        # Format with timezone name for clarity
        formatted_time = current_dt.strftime("%Y-%m-%d %H:%M:%S %Z")
        iso_time = current_dt.isoformat()
        
        return f"Current time in {timezone}: {formatted_time} (ISO: {iso_time})"
        
    except Exception as e:
        return f"Error getting time for timezone '{timezone}': {str(e)}. Try 'UTC' or format like 'America/New_York'"

@tool
def current_weather(city: str) -> str:
    """Get current weather information for a city.
    
    Args:
        city (str): City name (e.g., "Seattle", "London", "Tokyo")
        
    Returns:
        str: Weather information for the specified city
    """
    try:
        # This is a mock implementation for demonstration
        # In production, integrate with a real weather API like OpenWeatherMap
        
        # Mock weather data for demonstration
        mock_weather_data = {
            "seattle": "Partly cloudy, 18°C (64°F), light rain expected",
            "london": "Overcast, 12°C (54°F), moderate humidity",
            "tokyo": "Sunny, 22°C (72°F), clear skies",
            "new york": "Cloudy, 15°C (59°F), windy conditions",
            "paris": "Light rain, 14°C (57°F), high humidity",
            "sydney": "Sunny, 25°C (77°F), gentle breeze",
        }
        
        city_lower = city.lower()
        weather = mock_weather_data.get(city_lower, f"Weather data not available for {city}")
        
        if weather.startswith("Weather data not available"):
            # Provide helpful message
            available_cities = ", ".join(mock_weather_data.keys())
            return f"{weather}. Mock data available for: {available_cities}. In production, this would connect to a real weather API."
        
        return f"Weather in {city}: {weather}"
        
    except Exception as e:
        return f"Error getting weather for {city}: {str(e)}"

@tool
def timezone_converter(time_str: str, from_tz: str, to_tz: str) -> str:
    """Convert time from one timezone to another.
    
    Args:
        time_str (str): Time in format "YYYY-MM-DD HH:MM" or "HH:MM"
        from_tz (str): Source timezone (e.g., "America/New_York")
        to_tz (str): Target timezone (e.g., "Europe/London")
        
    Returns:
        str: Converted time information
    """
    try:
        # Handle different time formats
        if len(time_str.split()) == 1 and ":" in time_str:
            # Just time provided, use today's date
            today = datetime.now().strftime("%Y-%m-%d")
            time_str = f"{today} {time_str}"
        
        # Parse the time
        dt_naive = datetime.strptime(time_str, "%Y-%m-%d %H:%M")
        
        # Add source timezone
        from_timezone = ZoneInfo(from_tz)
        dt_from = dt_naive.replace(tzinfo=from_timezone)
        
        # Convert to target timezone
        to_timezone = ZoneInfo(to_tz)
        dt_to = dt_from.astimezone(to_timezone)
        
        result = f"Time conversion:\n"
        result += f"  From: {dt_from.strftime('%Y-%m-%d %H:%M %Z')} ({from_tz})\n"
        result += f"  To:   {dt_to.strftime('%Y-%m-%d %H:%M %Z')} ({to_tz})"
        
        return result
        
    except Exception as e:
        return f"Error converting time: {str(e)}. Use format 'YYYY-MM-DD HH:MM' or 'HH:MM'"

# =============================================================================
# LITELLM INTEGRATION
# =============================================================================

def check_environment_variables() -> tuple[bool, str]:
    """Check if required environment variables are set.
    
    Returns:
        tuple: (all_set, status_message)
    """
    config = PROVIDER_CONFIGS.get(MODEL_PROVIDER)
    if not config:
        return False, f"❌ Unknown provider: {MODEL_PROVIDER}"
    
    missing_vars = []
    for var in config["env_vars"]:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        return False, f"❌ Missing environment variables: {', '.join(missing_vars)}"
    
    return True, f"✅ Environment configured for {config['description']}"

def create_openai_agent() -> Agent:
    """Create and configure the OpenAI agent with LiteLLM.
    
    Returns:
        Agent: Configured Strands agent instance
    """
    # Configure logging
    logging.getLogger("strands").setLevel(LOG_LEVEL)
    
    # Check environment variables
    env_ok, env_msg = check_environment_variables()
    print(env_msg)
    
    if not env_ok:
        print("\n🔧 Setup Instructions:")
        config = PROVIDER_CONFIGS.get(MODEL_PROVIDER, {})
        
        if MODEL_PROVIDER == "openai":
            print("1. Get API key from: https://platform.openai.com/api-keys")
            print("2. Set environment variable: export OPENAI_API_KEY='your-key-here'")
        elif MODEL_PROVIDER == "azure":
            print("1. Set up Azure OpenAI resource")
            print("2. Set environment variables:")
            print("   export AZURE_API_KEY='your-key'")
            print("   export AZURE_API_BASE='https://your-resource.openai.azure.com/'")
            print("   export AZURE_API_VERSION='2024-02-15-preview'")
        elif MODEL_PROVIDER == "anthropic":
            print("1. Get API key from: https://console.anthropic.com/")
            print("2. Set environment variable: export ANTHROPIC_API_KEY='your-key-here'")
        
        print("3. Run this script again")
        sys.exit(1)
    
    # Get model configuration
    config = PROVIDER_CONFIGS[MODEL_PROVIDER]
    model_id = config["model_id"]
    
    # Configure LiteLLM model
    litellm_model = LiteLLMModel(
        model_id=model_id,
        params=MODEL_PARAMS,
    )
    
    # Define available tools
    available_tools = [
        current_time,
        current_weather,
        timezone_converter,
        # Add your custom tools here
    ]
    
    # Create agent
    agent = Agent(
        system_prompt=SYSTEM_PROMPT,
        model=litellm_model,
        tools=available_tools,
    )
    
    return agent

# =============================================================================
# INTERACTIVE MODE FUNCTIONS
# =============================================================================

# ANSI color codes for terminal output
class Colors:
    CYAN = '\033[96m'       # User query color
    GREEN = '\033[92m'      # Agent response color
    YELLOW = '\033[93m'     # Warning/info color
    RED = '\033[91m'        # Error color
    BOLD = '\033[1m'        # Bold text
    RESET = '\033[0m'       # Reset to default

def get_user_input(prompt: str) -> str:
    """Get user input with proper error handling."""
    try:
        user_input = input(prompt).strip()
        return user_input
    except (EOFError, KeyboardInterrupt):
        print(f"\n{Colors.YELLOW}{EXIT_MESSAGE}{Colors.RESET}")
        sys.exit(0)
    except Exception as e:
        print(f"{Colors.RED}Input error: {e}{Colors.RESET}")
        return ""

def run_interactive_mode(agent: Agent) -> None:
    """Run the agent in interactive mode."""
    print(WELCOME_MESSAGE)
    
    # Show current configuration
    config = PROVIDER_CONFIGS.get(MODEL_PROVIDER, {})
    print(f"🔧 Configuration: {config.get('description', MODEL_PROVIDER)}")
    print(f"🤖 Model: {config.get('model_id', MODEL_ID)}")
    
    try:
        while True:
            user_input = get_user_input(f"\n{Colors.CYAN}{Colors.BOLD}☁️ > {Colors.RESET}")
            
            if not user_input:
                print("Please enter a question or type 'exit' to quit.")
                continue
            
            if user_input.lower() in ['exit', 'quit', 'bye', 'goodbye']:
                print(f"\n{Colors.YELLOW}{EXIT_MESSAGE}{Colors.RESET}")
                break
            
            if user_input.lower() == 'help':
                print("""
📚 Example Commands:

🕐 Time & Timezone:
  • "What time is it in Tokyo?"
  • "Current time in America/New_York"
  • "Convert 14:30 from UTC to America/Los_Angeles"

🌤️ Weather:
  • "What's the weather in London?"
  • "How's the weather in Seattle?"
  • "Weather forecast for Paris"

🔍 General Help:
  • "Explain quantum computing"
  • "Help me write a Python function"
  • "What are the benefits of cloud computing?"

💡 Available Tools:
  • current_time - Get time in any timezone
  • current_weather - Get weather for cities (mock data)
  • timezone_converter - Convert times between timezones
""")
                continue

            try:
                print("🤔 Processing your request...")
                print(f"\n{Colors.GREEN}☁️ {AGENT_NAME}: ", end="", flush=True)
                response = agent(user_input)
                print(f"{response}{Colors.RESET}")
            except Exception as e:
                print(f"\n{Colors.RED}❌ Error: {str(e)}{Colors.RESET}")
                print("Please try rephrasing your question or check your API configuration.")
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}👋 {EXIT_MESSAGE}{Colors.RESET}")

def run_single_query(agent: Agent, query: str) -> str:
    """Run a single query against the agent.
    
    Args:
        agent (Agent): The configured OpenAI agent
        query (str): The query to process
    
    Returns:
        str: Agent response
    """
    try:
        return agent(query)
    except Exception as e:
        return f"Error processing query: {str(e)}"

# =============================================================================
# MAIN EXECUTION
# =============================================================================

if __name__ == "__main__":
    """
    Main execution block.
    
    Usage Examples:
    1. Interactive mode: python openai-agent.py
    2. Single query: python openai-agent.py "What time is it in London?"
    3. Import as module: from openai_agent import create_openai_agent
    
    Environment Variables (choose based on MODEL_PROVIDER):
    
    OpenAI:
    - OPENAI_API_KEY
    
    Azure OpenAI:
    - AZURE_API_KEY
    - AZURE_API_BASE  
    - AZURE_API_VERSION
    
    Anthropic:
    - ANTHROPIC_API_KEY
    """
    
    print("🚀 Initializing OpenAI Agent...")
    
    try:
        agent = create_openai_agent()
        print("✅ OpenAI agent ready!")
        
        # Check for command line arguments
        if len(sys.argv) > 1:
            # Single query mode
            query = " ".join(sys.argv[1:])
            print(f"Query: {query}")
            response = run_single_query(agent, query)
            print(f"Response: {response}")
        else:
            # Interactive mode
            run_interactive_mode(agent)
            
    except KeyboardInterrupt:
        print(f"\n{EXIT_MESSAGE}")
    except Exception as e:
        print(f"❌ Failed to initialize agent: {str(e)}")
        sys.exit(1)

# =============================================================================
# CUSTOMIZATION EXAMPLES
# =============================================================================

"""
EXAMPLE CUSTOMIZATIONS:

1. Business Analyst Assistant:
   AGENT_NAME = "BusinessAnalyst"
   MODEL_PROVIDER = "openai"
   MODEL_ID = "gpt-4o"
   SYSTEM_PROMPT = '''You are a business analyst assistant helping with data analysis,
   market research, and business intelligence. Provide actionable insights and
   data-driven recommendations.'''

2. Educational Assistant:
   AGENT_NAME = "EduHelper"
   MODEL_PROVIDER = "azure"
   MODEL_ID = "azure/gpt-4o-mini"
   SYSTEM_PROMPT = '''You are an educational assistant helping students learn.
   Explain concepts clearly, provide examples, and encourage learning through
   interactive questions and exercises.'''

3. Development Assistant:
   AGENT_NAME = "DevAssistant"
   MODEL_PROVIDER = "anthropic"
   MODEL_ID = "claude-3-haiku-20240307"
   SYSTEM_PROMPT = '''You are a coding assistant helping with software development.
   Provide code examples, explain programming concepts, help debug issues,
   and suggest best practices.'''
"""
