#!/usr/bin/env python3
# Shebang above - allows direct execution on Unix systems
"""
Lab 10: MCP Server Integration                              # Module docstring - describes file purpose
Demonstrates connecting agents to external data via MCP servers.

2026 SDK update: the original version of this lab called
`MCPClient.start()` / `.stop()` imperatively and had to remember to call
`.stop()` in a `finally` block. The current recommended pattern is to use
MCPClient as a context manager (`with mcp_client:`), which guarantees the
underlying stdio subprocess is started and torn down correctly even if an
exception is raised - the same reason context managers are preferred for
files and network connections in general.
"""

from strands import Agent                                   # Import Agent class - core Strands framework component
from strands.tools.mcp import MCPClient                     # Import MCPClient - connects to MCP servers
from mcp import StdioServerParameters, stdio_client         # Import MCP transport components
from dotenv import load_dotenv                              # Import load_dotenv - loads .env file variables
import sys

# ANSI color codes for terminal output
class Colors:
    CYAN = '\033[96m'       # User query color
    GREEN = '\033[92m'      # Agent response color
    YELLOW = '\033[93m'     # Warning/info color
    RED = '\033[91m'        # Error color
    BLUE = '\033[94m'       # MCP info color
    MAGENTA = '\033[95m'    # Tool info color
    BOLD = '\033[1m'        # Bold text
    RESET = '\033[0m'       # Reset to default

def main():                                                 # Main function - entry point for script logic
    load_dotenv()                                           # Reads .env file and sets environment variables
    
    print("=== Lab 10: MCP Server Integration ===\n")
    
    # ========================================================================
    # STEP 1: Create MCP Client
    # ========================================================================
    
    print(f"{Colors.BLUE}Setting up MCP connection...{Colors.RESET}")
    print("Connecting to AWS Documentation MCP Server...")
    
    # Create MCP client for AWS Documentation server. Creating the client
    # does NOT start the subprocess yet - that only happens once we enter
    # the `with` block below.
    aws_docs_mcp = MCPClient(
        lambda: stdio_client(
            StdioServerParameters(
                command="uvx",
                args=["awslabs.aws-documentation-mcp-server@latest"],
            )
        )
    )

    # ========================================================================
    # STEP 2-4: Everything that touches the MCP connection happens inside
    # the `with` block. Entering the block starts the server; leaving it
    # (normally, or via an exception) always stops it - no `finally` needed.
    # ========================================================================
    try:
        with aws_docs_mcp:
            print(f"{Colors.GREEN}✅ MCP server started{Colors.RESET}")

            print(f"\n{Colors.BLUE}Discovering available tools...{Colors.RESET}")
            mcp_tools = aws_docs_mcp.list_tools_sync()

            print(f"{Colors.MAGENTA}Found {len(mcp_tools)} tools from MCP server:{Colors.RESET}")
            for tool in mcp_tools:
                tool_name = getattr(tool, 'name', str(tool))
                print(f"  🔧 {tool_name}")
            print()

            system_prompt = """
            You are an AWS documentation expert assistant.
            
            CAPABILITIES:
            - Search AWS documentation for accurate information
            - Explain AWS services and features
            - Provide best practices and recommendations
            - Answer technical questions about AWS
            
            GUIDELINES:
            - Always search the documentation before answering
            - Cite specific documentation when possible
            - Provide practical, actionable advice
            - Acknowledge when information might be outdated
            """

            def colored_callback(**kwargs):
                data = kwargs.get("data", "")
                if data:
                    print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)

                tool_name = kwargs.get("tool_name")
                if tool_name:
                    print(f"\n{Colors.MAGENTA}🔧 Using tool: {tool_name}{Colors.RESET}")

            print("Creating agent with MCP tools...")
            mcp_agent = Agent(
                system_prompt=system_prompt,
                tools=mcp_tools,
                callback_handler=colored_callback
            )
            print(f"{Colors.GREEN}✅ MCP-enabled agent ready!{Colors.RESET}\n")

            # ================================================================
            # Test MCP Integration
            # ================================================================
            print("=== Testing MCP Integration ===\n")

            test_queries = [
                "How do I create an S3 bucket with versioning enabled?",
                "What are the best practices for Lambda function security?",
                "Explain the difference between S3 Standard and S3 Glacier",
            ]

            for i, query in enumerate(test_queries, 1):
                print(f"{Colors.CYAN}Query {i}: {query}{Colors.RESET}")
                print("-" * 60)

                try:
                    print(f"{Colors.GREEN}Agent: ", end="")
                    mcp_agent(query)
                    print(f"{Colors.RESET}\n")
                except Exception as e:
                    print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")

            # ================================================================
            # Explain MCP Architecture
            # ================================================================
            print("=== How MCP Works ===")
            print("""
            🔌 MCP ARCHITECTURE:
            
            ┌─────────────┐     MCP Protocol     ┌─────────────┐
            │   Agent     │ ◄──────────────────► │ MCP Server  │
            │  (Client)   │    stdio transport    │ (AWS Docs)  │
            └─────────────┘                       └─────────────┘
            
            1. MCPClient connects to MCP server via stdio
            2. Server exposes tools (search, read, etc.)
            3. Agent discovers tools automatically
            4. Agent calls tools as needed during conversation
            
            💡 BENEFITS:
            - Standardized protocol for tool integration
            - Auto-discovery of available tools
            - Easy to swap data sources
            - Decoupled architecture
            - MCP progress notifications: the current SDK surfaces
              long-running MCP tool progress via MCPClient, so an agent
              calling a slow tool can report intermediate status instead
              of appearing to hang
            """)

            # ================================================================
            # Interactive Mode - still inside the `with` block so the
            # connection stays alive for the whole conversation
            # ================================================================
            print("\n=== Interactive Mode ===")
            print("Ask questions about AWS (type 'quit' to exit):\n")

            try:
                while True:
                    user_input = input(f"{Colors.CYAN}{Colors.BOLD}You: {Colors.RESET}").strip()

                    if user_input.lower() in ['quit', 'exit']:
                        break

                    if not user_input:
                        continue

                    try:
                        print(f"\n{Colors.GREEN}Agent: ", end="")
                        mcp_agent(user_input)
                        print(f"{Colors.RESET}\n")
                    except Exception as e:
                        print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")

            except KeyboardInterrupt:
                print(f"\n\n{Colors.YELLOW}👋 Goodbye!{Colors.RESET}")
        # Leaving the `with` block (even via break/KeyboardInterrupt above)
        # automatically stops the MCP server subprocess here.
        print(f"{Colors.BLUE}MCP connection closed.{Colors.RESET}")

    except Exception as e:
        print(f"{Colors.RED}❌ Failed to start or use MCP server: {e}{Colors.RESET}")
        print(f"\n{Colors.YELLOW}💡 Troubleshooting:{Colors.RESET}")
        print("1. Install uvx: pip install uv")
        print("2. Ensure internet connection for server download")
        print("3. Check if uvx is in your PATH")
        sys.exit(1)

if __name__ == "__main__":                                  # Guard clause - only runs when executed directly
    main()                                                  # Execute main function
