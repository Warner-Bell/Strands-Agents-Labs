#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║            LAB 10 CHALLENGE SOLUTION: Build an MCP-Connected Agent           ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  This is the completed solution for reference.                               ║
║  Try to complete challenge_mcp.py on your own first!                         ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

from strands import Agent
from dotenv import load_dotenv
from strands.tools.mcp import MCPClient
from mcp import StdioServerParameters, stdio_client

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
    
    print("=== Lab 10 Challenge Solution: MCP Documentation Agent ===\n")
    
    print(f"{Colors.BLUE}Creating MCP client...{Colors.RESET}")
    
    try:
        mcp_client = MCPClient(
            lambda: stdio_client(
                StdioServerParameters(
                    command="uvx",
                    args=["awslabs.aws-documentation-mcp-server@latest"],
                )
            )
        )
        print(f"{Colors.GREEN}✅ MCP client created{Colors.RESET}")
    except Exception as e:
        print(f"{Colors.RED}❌ Failed to create MCP client: {e}{Colors.RESET}")
        return

    print(f"{Colors.BLUE}Starting MCP server...{Colors.RESET}")
    
    try:
        mcp_client.start()
        print(f"{Colors.GREEN}✅ MCP server started{Colors.RESET}")
    except Exception as e:
        print(f"{Colors.RED}❌ Failed to start server: {e}{Colors.RESET}")
        print("💡 Make sure uvx is installed: pip install uv")
        return
    
    print(f"\n{Colors.BLUE}Discovering tools...{Colors.RESET}")
    
    try:
        tools = mcp_client.list_tools_sync()
        print(f"{Colors.MAGENTA}Found {len(tools)} tools{Colors.RESET}")
    except Exception as e:
        print(f"{Colors.RED}❌ Failed to discover tools: {e}{Colors.RESET}")
        return
    
    system_prompt = """
    You are a documentation assistant.
    
    CAPABILITIES:
    - Search AWS documentation for information
    - Explain services and features
    - Provide best practices and recommendations
    
    GUIDELINES:
    - Always search before answering
    - Cite sources when possible
    - Be concise and helpful
    """
    
    def colored_callback(**kwargs):
        data = kwargs.get("data", "")
        if data:
            print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)
    
    print(f"\n{Colors.BLUE}Creating agent with MCP tools...{Colors.RESET}")
    
    try:
        agent = Agent(
            system_prompt=system_prompt,
            tools=tools,
            callback_handler=colored_callback
        )
        print(f"{Colors.GREEN}✅ Agent ready!{Colors.RESET}\n")
    except Exception as e:
        print(f"{Colors.RED}❌ Failed to create agent: {e}{Colors.RESET}")
        return
    
    test_queries = [
        "What is Amazon S3 and what are its main features?",
        "What are best practices for Lambda function performance?",
    ]
    
    print("=== Testing MCP Agent ===\n")
    
    for i, query in enumerate(test_queries, 1):
        print(f"{Colors.CYAN}Query {i}: {query}{Colors.RESET}")
        print("-" * 50)
        
        try:
            print(f"{Colors.GREEN}Agent: ", end="")
            agent(query)
            print(f"{Colors.RESET}\n")
        except Exception as e:
            print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")
    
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
        print(f"{Colors.BLUE}Stopping MCP server...{Colors.RESET}")
        try:
            mcp_client.stop()
            print(f"{Colors.GREEN}✅ Server stopped{Colors.RESET}")
        except:
            pass


if __name__ == "__main__":
    main()
