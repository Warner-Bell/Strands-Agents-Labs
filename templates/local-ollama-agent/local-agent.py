#!/usr/bin/env python3
"""
Local Agent Template - Ollama Configuration
===========================================

A robust, customizable template for creating local Strands agents with Ollama
for privacy-focused, offline AI processing. Perfect for sensitive data environments.

Author: TechStar
Created: 2025-11-15
Based on: Ollama File Operations Tutorial (Lab 2)
"""

import logging
import os
import sys
from pathlib import Path
from typing import Optional

import requests
from strands import Agent, tool
from strands.models.ollama import OllamaModel

# =============================================================================
# CONFIGURATION SECTION - CUSTOMIZE THESE VALUES
# =============================================================================

# Logging Configuration
# Options: DEBUG, INFO, WARNING, ERROR, CRITICAL
LOG_LEVEL = logging.INFO

# Agent Configuration
AGENT_NAME = "LocalAgent"  # Customize: "PrivateAssistant", "OfflineHelper", "SecureAgent"

# Ollama Configuration
OLLAMA_HOST = "http://localhost:11434"  # Default Ollama server
MODEL_ID = "llama3.2:1b"               # Customize: "llama3.2:3b", "llama3.2:7b", "mistral:7b"

# Model Parameters
MODEL_PARAMS = {
    "max_tokens": 4096,     # Maximum response length
    "temperature": 0.7,     # Response creativity (0.0-1.0)
    "top_p": 0.9,          # Nucleus sampling parameter
    "stream": True,        # Enable streaming responses
}

# System Prompt - CUSTOMIZE THIS FOR YOUR USE CASE
SYSTEM_PROMPT = """You are a helpful local AI assistant running entirely on this machine.
All processing happens locally for maximum privacy and security.

Your capabilities include:
- File operations (read, write, list directories)
- Text analysis and summarization
- Code assistance and explanation
- General question answering

Key principles:
- Prioritize user privacy and data security
- Provide clear, helpful responses
- Explain your actions when performing file operations
- Be honest about limitations

CUSTOMIZE THIS PROMPT FOR YOUR SPECIFIC USE CASE:
- For Privacy-focused: "You are a privacy-first assistant that never sends data externally..."
- For Development: "You are a local coding assistant helping with software development..."
- For Research: "You are a research assistant helping with document analysis..."
- For Education: "You are an educational assistant helping with learning and study..."
"""

# Interactive Mode Configuration
WELCOME_MESSAGE = f"""
🏠 {AGENT_NAME}: Hello! I'm your local AI assistant.
All processing happens on your machine for maximum privacy.
I can help with file operations, analysis, and general questions.
Type 'exit', 'quit', or 'bye' to end our conversation.
"""

EXIT_MESSAGE = "Thank you for using your local assistant! 🏠"

# =============================================================================
# FILE OPERATION TOOLS
# =============================================================================

@tool
def file_read(file_path: str) -> str:
    """Read a file and return its content.
    
    Args:
        file_path (str): Path to the file to read
        
    Returns:
        str: Content of the file or error message
    """
    try:
        resolved_path = Path(file_path).resolve()
        
        # Security: Basic path validation
        if str(resolved_path).startswith(('/etc/', '/sys/', '/proc/')):
            return f"Error: Access to system files is restricted for security."
        
        with open(resolved_path, 'r', encoding='utf-8') as file:
            content = file.read()
            
        # Limit content size for display
        if len(content) > 10000:
            return f"File content (first 10,000 chars):\n{content[:10000]}\n\n[Content truncated - file is {len(content)} characters total]"
        
        return f"File content:\n{content}"
        
    except FileNotFoundError:
        return f"Error: File '{file_path}' not found."
    except PermissionError:
        return f"Error: Permission denied accessing '{file_path}'."
    except UnicodeDecodeError:
        return f"Error: File '{file_path}' appears to be binary or uses unsupported encoding."
    except Exception as e:
        return f"Error reading file: {str(e)}"

@tool
def file_write(file_path: str, content: str) -> str:
    """Write content to a file.
    
    Args:
        file_path (str): Path to the file to write
        content (str): Content to write to the file
        
    Returns:
        str: Success or error message
    """
    try:
        resolved_path = Path(file_path).resolve()
        
        # Security: Basic path validation
        if str(resolved_path).startswith(('/etc/', '/sys/', '/proc/', '/usr/', '/bin/')):
            return f"Error: Writing to system directories is restricted for security."
        
        # Create parent directories if needed
        resolved_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(resolved_path, 'w', encoding='utf-8') as file:
            file.write(content)
            
        return f"✅ Successfully wrote {len(content)} characters to '{file_path}'"
        
    except PermissionError:
        return f"Error: Permission denied writing to '{file_path}'."
    except Exception as e:
        return f"Error writing file: {str(e)}"

@tool
def list_directory(directory_path: str = ".") -> str:
    """List files and directories in the specified path.
    
    Args:
        directory_path (str): Path to directory to list (default: current directory)
        
    Returns:
        str: Formatted listing of directory contents
    """
    try:
        resolved_path = Path(directory_path).resolve()
        
        if not resolved_path.exists():
            return f"Error: Directory '{directory_path}' does not exist."
        
        if not resolved_path.is_dir():
            return f"Error: '{directory_path}' is not a directory."
        
        items = list(resolved_path.iterdir())
        
        if not items:
            return f"Directory '{resolved_path}' is empty."
        
        # Separate files and directories
        directories = []
        files = []
        
        for item in sorted(items):
            if item.is_dir():
                directories.append(f"📁 {item.name}/")
            else:
                try:
                    size = item.stat().st_size
                    if size < 1024:
                        size_str = f"{size} B"
                    elif size < 1024 * 1024:
                        size_str = f"{size/1024:.1f} KB"
                    else:
                        size_str = f"{size/(1024*1024):.1f} MB"
                    files.append(f"📄 {item.name} ({size_str})")
                except:
                    files.append(f"📄 {item.name}")
        
        result = f"📂 Contents of '{resolved_path}':\n"
        result += f"Total items: {len(items)}\n\n"
        
        if directories:
            result += "📁 Directories:\n"
            for dir_item in directories:
                result += f"  {dir_item}\n"
            result += "\n"
        
        if files:
            result += "📄 Files:\n"
            for file_item in files:
                result += f"  {file_item}\n"
        
        return result
        
    except PermissionError:
        return f"Error: Permission denied accessing '{directory_path}'."
    except Exception as e:
        return f"Error listing directory: {str(e)}"

@tool
def text_analyzer(text: str) -> str:
    """Analyze text and provide statistics.
    
    Args:
        text (str): Text to analyze
        
    Returns:
        str: Text analysis results
    """
    try:
        if not text.strip():
            return "Error: No text provided for analysis."
        
        # Basic text statistics
        char_count = len(text)
        word_count = len(text.split())
        line_count = len(text.splitlines())
        paragraph_count = len([p for p in text.split('\n\n') if p.strip()])
        
        # Character analysis
        alpha_count = sum(1 for c in text if c.isalpha())
        digit_count = sum(1 for c in text if c.isdigit())
        space_count = sum(1 for c in text if c.isspace())
        
        result = f"📊 Text Analysis Results:\n"
        result += f"  📏 Characters: {char_count:,}\n"
        result += f"  📝 Words: {word_count:,}\n"
        result += f"  📄 Lines: {line_count:,}\n"
        result += f"  📋 Paragraphs: {paragraph_count:,}\n"
        result += f"  🔤 Letters: {alpha_count:,}\n"
        result += f"  🔢 Digits: {digit_count:,}\n"
        result += f"  ⭐ Spaces: {space_count:,}\n"
        
        if word_count > 0:
            avg_word_length = alpha_count / word_count
            result += f"  📐 Avg word length: {avg_word_length:.1f} characters\n"
        
        return result
        
    except Exception as e:
        return f"Error analyzing text: {str(e)}"

# =============================================================================
# OLLAMA INTEGRATION
# =============================================================================

def check_ollama_status() -> tuple[bool, str]:
    """Check if Ollama is running and available.
    
    Returns:
        tuple: (is_running, status_message)
    """
    try:
        response = requests.get(f"{OLLAMA_HOST}/api/tags", timeout=5)
        if response.status_code == 200:
            models = response.json().get("models", [])
            model_names = [model["name"] for model in models]
            
            if MODEL_ID in model_names:
                return True, f"✅ Ollama is running. Model '{MODEL_ID}' is available."
            else:
                available = ", ".join(model_names) if model_names else "None"
                return False, f"⚠️ Ollama is running but model '{MODEL_ID}' not found. Available: {available}"
        else:
            return False, f"❌ Ollama server responded with status {response.status_code}"
            
    except requests.exceptions.ConnectionError:
        return False, f"❌ Cannot connect to Ollama at {OLLAMA_HOST}. Is Ollama running?"
    except requests.exceptions.Timeout:
        return False, f"❌ Timeout connecting to Ollama at {OLLAMA_HOST}"
    except Exception as e:
        return False, f"❌ Error checking Ollama status: {str(e)}"

def create_local_agent() -> Agent:
    """Create and configure the local Strands agent with Ollama.
    
    Returns:
        Agent: Configured local Strands agent instance
    """
    # Configure logging
    logging.getLogger("strands").setLevel(LOG_LEVEL)
    
    # Check Ollama status
    is_running, status_msg = check_ollama_status()
    print(status_msg)
    
    if not is_running:
        print("\n🔧 Setup Instructions:")
        print("1. Install Ollama: https://ollama.com/download")
        print("2. Start Ollama: ollama serve")
        print(f"3. Download model: ollama pull {MODEL_ID}")
        print("4. Run this script again")
        sys.exit(1)
    
    # Configure Ollama model
    ollama_model = OllamaModel(
        model_id=MODEL_ID,
        host=OLLAMA_HOST,
        params=MODEL_PARAMS,
    )
    
    # Define available tools
    available_tools = [
        file_read,
        file_write,
        list_directory,
        text_analyzer,
        # Add your custom tools here
    ]
    
    # Create agent
    agent = Agent(
        system_prompt=SYSTEM_PROMPT,
        model=ollama_model,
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
    
    try:
        while True:
            user_input = get_user_input(f"\n{Colors.CYAN}{Colors.BOLD}🏠 > {Colors.RESET}")
            
            if not user_input:
                print("Please enter a question or type 'exit' to quit.")
                continue
            
            if user_input.lower() in ['exit', 'quit', 'bye', 'goodbye']:
                print(f"\n{Colors.YELLOW}{EXIT_MESSAGE}{Colors.RESET}")
                break
            
            if user_input.lower() == 'help':
                print("""
📚 Example Commands:

📖 File Operations:
  • "Read the file config.txt and summarize it"
  • "Create a file called notes.txt with my meeting notes"
  • "List all files in the current directory"

📊 Text Analysis:
  • "Analyze this text: [your text here]"
  • "Count words in this paragraph: [text]"

💡 General Help:
  • "Explain how machine learning works"
  • "Help me write a Python function"
  • "Summarize the key points of [topic]"

🔒 Privacy Note: All processing happens locally on your machine.
""")
                continue

            try:
                print(f"\n{Colors.GREEN}🏠 {AGENT_NAME}: ", end="", flush=True)
                response = agent(user_input)
                print(f"{response}{Colors.RESET}")
            except Exception as e:
                print(f"\n{Colors.RED}❌ Error: {str(e)}{Colors.RESET}")
                print("Please try rephrasing your question or check if Ollama is still running.")
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}👋 {EXIT_MESSAGE}{Colors.RESET}")

def run_single_query(agent: Agent, query: str) -> str:
    """Run a single query against the agent.
    
    Args:
        agent (Agent): The configured local agent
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
    1. Interactive mode: python local-agent.py
    2. Single query: python local-agent.py "What files are in this directory?"
    3. Import as module: from local_agent import create_local_agent
    
    Prerequisites:
    - Ollama installed and running (ollama serve)
    - Model downloaded (ollama pull llama3.2:1b)
    """
    
    print("🚀 Initializing Local Agent...")
    
    try:
        agent = create_local_agent()
        print("✅ Local agent ready!")
        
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

1. Privacy-Focused Assistant:
   AGENT_NAME = "PrivateAssistant"
   SYSTEM_PROMPT = '''You are a privacy-first AI assistant that processes all data locally.
   Never suggest sending data to external services. Focus on local file processing,
   analysis, and assistance while maintaining complete data privacy.'''

2. Development Assistant:
   AGENT_NAME = "DevHelper"
   SYSTEM_PROMPT = '''You are a local coding assistant helping with software development.
   You can read code files, explain functions, suggest improvements, and help debug issues.
   All code analysis happens locally for maximum security.'''

3. Research Assistant:
   AGENT_NAME = "ResearchHelper"
   SYSTEM_PROMPT = '''You are a research assistant helping with document analysis and research tasks.
   You can read research papers, summarize content, extract key points, and help organize information.
   All document processing is done locally to protect sensitive research data.'''

4. Educational Assistant:
   AGENT_NAME = "StudyBuddy"
   SYSTEM_PROMPT = '''You are an educational assistant helping with learning and study.
   You can explain concepts, analyze study materials, create summaries, and answer questions.
   All learning materials are processed locally to maintain student privacy.'''
"""
