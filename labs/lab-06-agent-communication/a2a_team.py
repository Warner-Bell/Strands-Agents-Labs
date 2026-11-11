#!/usr/bin/env python3
"""
Lab 6 (extension): Real Agent-to-Agent (A2A) Protocol
========================================================
The original version of this lab's README talked about an "A2A protocol"
using pseudocode (`primary_agent.delegate(..., to=employee_agent)`) that
didn't correspond to any real Strands API. This file demonstrates the
*actual* A2A protocol support the SDK ships today: `A2AServer` exposes a
Strands agent over HTTP using Google's Agent-to-Agent protocol, and
`A2AAgent` lets any other Strands agent - possibly running in a totally
different process, container, or company - call it as if it were local.

This is a two-part demo. Run the server first, then the client in a
second terminal:

    Terminal 1 (server):
        python lab-06-agent-communication/a2a_team.py server

    Terminal 2 (client):
        python lab-06-agent-communication/a2a_team.py client

Requires the A2A extras:
    pip install 'strands-agents[a2a]'
"""

import sys

from strands import Agent


def run_server() -> None:
    """Expose a calculator-style research agent over the A2A protocol."""
    from strands.multiagent.a2a import A2AServer
    from strands_tools import calculator

    def create_agent(context_id: str) -> Agent:
        # A fresh agent per A2A conversation (`context_id`) keeps callers
        # isolated from each other - one caller's chat history never
        # leaks into another's.
        return Agent(
            name="Research Assistant",
            description="A research and calculation assistant reachable over A2A.",
            system_prompt="You are a helpful research and calculation assistant.",
            tools=[calculator],
            callback_handler=None,
        )

    print("Starting A2A server on http://127.0.0.1:9000 ...")
    print("Agent card will be served at http://127.0.0.1:9000/.well-known/agent-card.json")
    print("Press Ctrl+C to stop.\n")

    server = A2AServer(agent_factory=create_agent, host="127.0.0.1", port=9000)
    server.serve()


def run_client() -> None:
    """Connect to the A2A server above as if it were a local Strands agent."""
    from strands.agent.a2a_agent import A2AAgent

    remote_agent = A2AAgent(endpoint="http://127.0.0.1:9000")

    print("Connecting to remote A2A agent at http://127.0.0.1:9000 ...")
    result = remote_agent("What is 12 factorial, and briefly explain why factorials grow so fast?")
    print("\n--- Remote agent response ---")
    print(result.message)

    # Remote agents can also be wrapped as a tool for a local orchestrator,
    # so a "coordinator" agent can transparently delegate to specialists
    # running on other machines:
    #
    #   from strands import Agent, tool
    #
    #   @tool
    #   def ask_research_assistant(question: str) -> str:
    #       """Ask the remote research assistant a question."""
    #       return str(remote_agent(question).message["content"][0]["text"])
    #
    #   coordinator = Agent(tools=[ask_research_assistant])
    #   coordinator("Use the research assistant to compute 9 squared")


def main() -> None:
    if len(sys.argv) < 2 or sys.argv[1] not in ("server", "client"):
        print(__doc__)
        sys.exit(1)

    if sys.argv[1] == "server":
        run_server()
    else:
        run_client()


if __name__ == "__main__":
    main()
