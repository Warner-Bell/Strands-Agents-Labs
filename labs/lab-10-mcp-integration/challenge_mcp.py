#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║              LAB 10 CHALLENGE: Build an MCP-Connected Agent                  ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  OBJECTIVE: Create an agent that uses MCP to access external documentation   ║
║                                                                              ║
║  SKILLS TESTED:                                                              ║
║  - Creating MCPClient instances                                              ║
║  - Starting and stopping MCP servers                                         ║
║  - Discovering tools from MCP servers                                        ║
║  - Building agents with MCP-provided tools                                   ║
║                                                                              ║
║  INSTRUCTIONS:                                                               ║
║  1. Replace all _____ blanks with the correct code                           ║
║  2. Follow the hints provided in comments                                    ║
║  3. Run the file to test your solution                                       ║
║  4. Compare with mcp_agent.py if you get stuck                               ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

from strands import Agent
from dotenv import load_dotenv

# TODO: Import MCP components
# HINT: from strands.tools.mcp import MCPClient
# HINT: from mcp import StdioServerParameters, stdio_client
# ANSWER FORMAT: MCPClient, StdioServerParameters, stdio_client
from strands.tools.mcp import _____
from mcp import _____, _____

class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

def main():
    load_dotenv()
    
    print("=== Lab 10 Challenge: MCP Documentation Agent ===\n")
    
    # ========================================================================
    # CHALLENGE PART A: Create MCP Client
    # ========================================================================
    # TODO: Create an MCPClient that connects to the AWS Documentation server
    #
    # The MCP client needs:
    # 1. A lambda function that returns a stdio_client
    # 2. StdioServerParameters with command and args
    #
    # HINT: The command is "uvx"
    # HINT: The args are ["awslabs.aws-documentation-mcp-server@latest"]
    # ANSWER FORMAT: MCPClient, stdio_client, StdioServerParameters, "uvx", "awslabs.aws-documentation-mcp-server@latest"
    
    print(f"{Colors.BLUE}Creating MCP client...{Colors.RESET}")
    
    try:
        mcp_client = _____(
            lambda: _____(
                _____(
                    command="_____",
                    args=["_____"],
                )
            )
        )
        print(f"{Colors.GREEN}✅ MCP client created{Colors.RESET}")
    except Exception as e:
        print(f"{Colors.RED}❌ Failed to create MCP client: {e}{Colors.RESET}")
        return
    
    # ========================================================================
    # CHALLENGE PART B: Start the MCP Server
    # ========================================================================
    # TODO: Start the MCP server
    # HINT: Call the start() method on the client
    # ANSWER FORMAT: start()
    
    print(f"{Colors.BLUE}Starting MCP server...{Colors.RESET}")
    
    try:
        mcp_client._____()
        print(f"{Colors.GREEN}✅ MCP server started{Colors.RESET}")
    except Exception as e:
        print(f"{Colors.RED}❌ Failed to start server: {e}{Colors.RESET}")
        print("💡 Make sure uvx is installed: pip install uv")
        return
    
    # ========================================================================
    # CHALLENGE PART C: Discover Tools
    # ========================================================================
    # TODO: Get the list of available tools from the MCP server
    # HINT: Use list_tools_sync() method
    # ANSWER FORMAT: list_tools_sync()
    
    print(f"\n{Colors.BLUE}Discovering tools...{Colors.RESET}")
    
    try:
        tools = mcp_client._____()
        print(f"{Colors.MAGENTA}Found {len(tools)} tools{Colors.RESET}")
    except Exception as e:
        print(f"{Colors.RED}❌ Failed to discover tools: {e}{Colors.RESET}")
        return
    
    # ========================================================================
    # CHALLENGE PART D: Create System Prompt
    # ========================================================================
    # TODO: Write a system prompt for a documentation assistant
    # HINT: Fill in words like "documentation", "AWS documentation", "services", "best practices", "search", "sources", "concise"
    
    system_prompt = """
    You are a _____ assistant.
    
    CAPABILITIES:
    - Search _____ for information
    - Explain _____ and features
    - Provide _____ and recommendations
    
    GUIDELINES:
    - Always _____ before answering
    - Cite _____ when possible
    - Be _____ and helpful
    """
    
    def colored_callback(**kwargs):
        data = kwargs.get("data", "")
        if data:
            print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)
    
    # ========================================================================
    # CHALLENGE PART E: Create Agent with MCP Tools
    # ========================================================================
    # TODO: Create an agent using the discovered MCP tools
    # HINT: Pass the tools list to the Agent constructor
    # ANSWER FORMAT: system_prompt=system_prompt, tools=tools
    
    print(f"\n{Colors.BLUE}Creating agent with MCP tools...{Colors.RESET}")
    
    try:
        agent = Agent(
            system_prompt=_____,
            tools=_____,
            callback_handler=colored_callback
        )
        print(f"{Colors.GREEN}✅ Agent ready!{Colors.RESET}\n")
    except Exception as e:
        print(f"{Colors.RED}❌ Failed to create agent: {e}{Colors.RESET}")
        return
    
    # ========================================================================
    # CHALLENGE PART F: Test the Agent
    # ========================================================================
    # TODO: Write test queries that will use the MCP tools
    # HINT: Ask about AWS services like S3, Lambda, EC2, etc.
    # EXAMPLE: "How do I create an S3 bucket?" or "What are Lambda best practices?"
    
    test_queries = [
        "_____",  # Ask about an AWS service
        "_____",  # Ask about best practices
    ]
    
    print("=== Testing MCP Agent ===\n")
    
    for i, query in enumerate(test_queries, 1):
        print(f"{Colors.CYAN}Query {i}: {query}{Colors.RESET}")
        print("-" * 50)
        
        try:
            print(f"{Colors.GREEN}Agent: ", end="")
            # TODO: Call the agent with the query
            # HINT: Just call the agent like a function: agent(query)
            _____(_____)
            print(f"{Colors.RESET}\n")
        except Exception as e:
            print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")
    
    # ========================================================================
    # CHALLENGE PART G: Interactive Mode with Cleanup
    # ========================================================================
    
    print("\n=== Interactive Mode ===")
    print("Ask documentation questions (type 'quit' to exit):\n")
    
    try:
        while True:
            user_input = input(f"{Colors.CYAN}{Colors.BOLD}You: {Colors.RESET}").strip()
            
            if user_input.lower() in ['quit', 'exit']:
                break
            
            if user_input:
                try:
                    print(f"\n{Colors.GREEN}Agent: ", end="")
                    agent(user_input)
                    print(f"{Colors.RESET}\n")
                except Exception as e:
                    print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")
                    
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}👋 Goodbye!{Colors.RESET}")
    finally:
        # TODO: Stop the MCP server when done
        # HINT: Call stop() on the client
        # ANSWER FORMAT: stop()
        print(f"{Colors.BLUE}Stopping MCP server...{Colors.RESET}")
        try:
            mcp_client._____()
            print(f"{Colors.GREEN}✅ Server stopped{Colors.RESET}")
        except:
            pass
    
    # ========================================================================
    # REFLECTION QUESTIONS
    # ========================================================================
    """
    Q1: What are the benefits of using MCP over custom tool implementations?
    A1: _____
    
    Q2: How does the agent discover what tools are available?
    A2: _____
    
    Q3: What other MCP servers could be useful for your projects?
    A3: _____
    
    Q4: How would you handle MCP server failures gracefully?
    A4: _____
    """

if __name__ == "__main__":
    main()
