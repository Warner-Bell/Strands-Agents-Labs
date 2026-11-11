#!/usr/bin/env python3
"""
Lab 6 (extension): Autonomous Agent Swarm
==========================================
Demonstrates the `strands.multiagent.Swarm` pattern: instead of a fixed
Research -> Writer -> Editor pipeline (see multi_agent_team.py's Graph
example), a Swarm lets agents autonomously decide when to hand off to a
teammate based on shared context and their own judgment.

Each agent in a Swarm is automatically equipped with a `handoff_to_agent`
tool it can call whenever it decides another specialist should take over.
There is no fixed edge list - the "workflow" emerges from the agents'
own decisions, bounded by safety limits (max_handoffs, max_iterations,
execution_timeout, node_timeout, repetitive-handoff detection).

Run from the /labs root directory:
    python lab-06-agent-communication/swarm_team.py
"""

from dotenv import load_dotenv
from strands import Agent
from strands.multiagent import Swarm


class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    BOLD = '\033[1m'
    RESET = '\033[0m'


def build_swarm() -> Swarm:
    researcher = Agent(
        name="researcher",
        description="Gathers facts and background information on a topic.",
        system_prompt="""
        You are a research specialist. Gather key facts on the given topic.
        If the request also needs writing or editing, hand off to the
        agent best suited for that next step.
        """,
    )

    writer = Agent(
        name="writer",
        description="Turns research and notes into engaging written content.",
        system_prompt="""
        You are a content writer. Turn research into an engaging short
        article. If the draft needs a final editing pass, hand off to the
        editor. Otherwise, present your draft as the final answer.
        """,
    )

    editor = Agent(
        name="editor",
        description="Polishes drafts for clarity, grammar, and tone.",
        system_prompt="""
        You are an editor. Polish the given draft for clarity, grammar,
        and tone, and present the final, ready-to-publish version as your
        answer. Do not hand off further once you've finished editing.
        """,
    )

    return Swarm(
        [researcher, writer, editor],
        entry_point=researcher,
        max_handoffs=8,
        max_iterations=8,
        execution_timeout=180.0,
        node_timeout=60.0,
        # Guard against agents ping-ponging back and forth forever:
        repetitive_handoff_detection_window=6,
        repetitive_handoff_min_unique_agents=2,
    )


def main():
    load_dotenv()

    print("=== Lab 6 Extension: Autonomous Swarm ===\n")
    swarm = build_swarm()
    print(f"{Colors.GREEN}✅ Swarm ready (researcher, writer, editor){Colors.RESET}\n")

    topic = "The environmental impact of electric vehicles"
    print(f"{Colors.CYAN}{Colors.BOLD}Task: Write a short article about: {topic}{Colors.RESET}\n")

    try:
        result = swarm(f"Write a short, well-researched article about: {topic}")

        print(f"\n{Colors.YELLOW}{'='*70}{Colors.RESET}")
        print(f"{Colors.YELLOW}Status: {result.status}{Colors.RESET}")
        print(f"{Colors.YELLOW}Handoff order: {[n.node_id for n in result.node_history]}{Colors.RESET}")
        print(f"{Colors.YELLOW}{'='*70}\n{Colors.RESET}")

        for node in result.node_history:
            print(f"{Colors.MAGENTA}--- {node.node_id} ---{Colors.RESET}")
            print(result.results[node.node_id].result)
            print()
    except Exception as e:
        print(f"{Colors.RED}Error running the swarm: {e}{Colors.RESET}")
        print(f"{Colors.YELLOW}💡 Make sure model provider credentials are configured.{Colors.RESET}")
        return

    print("""
    💡 KEY DIFFERENCE FROM THE GRAPH EXAMPLE:
    - Graph (multi_agent_team.py): you declare the exact edges
      (research -> writer -> editor). Execution order is fixed.
    - Swarm (this file): agents decide for themselves whether/when to hand
      off, using the `handoff_to_agent` tool the SDK injects automatically.
      The final `node_history` above shows the order the swarm actually
      chose at runtime - it may differ between runs.
    """)


if __name__ == "__main__":
    main()
