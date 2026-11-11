#!/usr/bin/env python3
# Shebang above - allows direct execution on Unix systems
"""
Lab 6: Multi-Agent Communication (Graph pattern)             # Module docstring - describes file purpose
Demonstrates creating a team of specialized agents that collaborate using
Strands' native `strands.multiagent.GraphBuilder` orchestration primitive.

2026 SDK update: earlier versions of this lab hand-rolled the Research ->
Writer -> Editor pipeline by manually calling three `Agent()` instances in
sequence and string-concatenating their outputs. That approach works, but
it re-implements (with less rigor) what the SDK's native `Graph` pattern
already provides: deterministic dependency-based execution order, automatic
output propagation between nodes, execution/timeout limits, and a
structured `GraphResult` you can inspect afterwards.

This version builds the same three-agent pipeline as a real Graph:

    research --> writer --> editor

For a fully autonomous alternative (agents decide amongst themselves who
should act next, instead of a fixed pipeline), see `swarm_team.py` in this
same lab, which uses `strands.multiagent.Swarm`.
"""

from strands import Agent                                   # Import Agent class - core Strands framework component
from strands.multiagent import GraphBuilder                 # Import GraphBuilder - builds deterministic multi-agent graphs
from dotenv import load_dotenv                              # Import load_dotenv - loads .env file variables

# ANSI color codes for terminal output
class Colors:
    CYAN = '\033[96m'       # User query color
    GREEN = '\033[92m'      # Agent response color
    YELLOW = '\033[93m'     # Warning/info color
    RED = '\033[91m'        # Error color
    BLUE = '\033[94m'       # Research agent color
    MAGENTA = '\033[95m'    # Editor agent color
    BOLD = '\033[1m'        # Bold text
    RESET = '\033[0m'       # Reset to default


def build_content_team_graph():
    """
    Build a Research -> Writer -> Editor Graph.

    Each node is a plain `Agent`. `GraphBuilder` wires the dependency edges,
    and the SDK takes care of running nodes in the correct order and
    passing each node's output as input to the nodes that depend on it -
    you no longer write that plumbing by hand.
    """
    # Research Agent - Gathers and organizes information
    research_agent = Agent(
        name="research",
        system_prompt="""
        You are a research specialist. Your role is to:
        - Gather key facts and information on any topic
        - Identify 3-5 main points or themes
        - Provide accurate, well-organized research summaries
        - Keep responses concise but comprehensive
        
        OUTPUT FORMAT:
        - Brief topic overview (1-2 sentences)
        - Key facts as bullet points
        - Any important considerations
        """,
    )

    # Writer Agent - Creates content from research
    writer_agent = Agent(
        name="writer",
        system_prompt="""
        You are a professional content writer. Your role is to:
        - Transform research into engaging, readable content
        - Write in a clear, accessible style
        - Structure content with logical flow
        - Create compelling introductions and conclusions
        
        OUTPUT FORMAT:
        - Engaging introduction
        - Well-organized body (2-3 paragraphs)
        - Strong conclusion
        """,
    )

    # Editor Agent - Reviews and improves content
    editor_agent = Agent(
        name="editor",
        system_prompt="""
        You are a professional editor. Your role is to:
        - Review content for clarity, flow, and engagement
        - Fix grammar, spelling, and punctuation
        - Improve word choice and sentence structure
        - Ensure consistency in tone and style
        
        OUTPUT FORMAT:
        - Brief assessment (1 sentence)
        - The polished, improved version of the content
        """,
    )

    builder = GraphBuilder()
    builder.add_node(research_agent, "research")
    builder.add_node(writer_agent, "writer")
    builder.add_node(editor_agent, "editor")

    # Sequential pipeline: research -> writer -> editor
    builder.add_edge("research", "writer")
    builder.add_edge("writer", "editor")

    # Guard against runaway execution (useful once graphs grow cycles)
    builder.set_execution_timeout(180.0)

    return builder.build()


def create_content(graph, topic: str) -> None:
    """
    Run the content creation Graph on a topic and print a summary of what
    each node produced.
    """
    print(f"\n{'='*70}")
    print(f"{Colors.CYAN}{Colors.BOLD}TOPIC: {topic}{Colors.RESET}")
    print(f"{'='*70}\n")

    result = graph(f"Research, write, and polish a short article about: {topic}")

    node_colors = {
        "research": Colors.BLUE,
        "writer": Colors.GREEN,
        "editor": Colors.MAGENTA,
    }
    node_labels = {
        "research": "📚 RESEARCH",
        "writer": "✍️  WRITING",
        "editor": "📝 EDITING",
    }

    # result.node_history preserves execution order; result.results maps
    # node_id -> NodeResult so we can print each stage's output in order.
    for node in result.node_history:
        node_id = node.node_id
        color = node_colors.get(node_id, Colors.RESET)
        label = node_labels.get(node_id, node_id.upper())
        node_output = result.results[node_id].result

        print(f"{color}{Colors.BOLD}{label}{Colors.RESET}")
        print("-" * 40)
        print(f"{color}{node_output}{Colors.RESET}\n")

    print(f"{'='*70}")
    print(f"{Colors.YELLOW}✅ Content creation complete! Status: {result.status}{Colors.RESET}")
    print(f"{Colors.YELLOW}Nodes executed: {[n.node_id for n in result.node_history]}{Colors.RESET}")
    print(f"{'='*70}\n")


def main():                                                 # Main function - entry point for script logic
    load_dotenv()                                           # Reads .env file and sets environment variables

    print("=== Lab 6: Multi-Agent Team Collaboration (Graph) ===\n")

    print("Building Research -> Writer -> Editor graph...")
    graph = build_content_team_graph()
    print(f"{Colors.GREEN}✅ Content team graph ready{Colors.RESET}\n")

    # ========================================================================
    # Test the team
    # ========================================================================
    print("=== Testing Multi-Agent Collaboration ===\n")

    test_topic = "The benefits of learning to code in 2026"
    try:
        create_content(graph, test_topic)
    except Exception as e:
        print(f"{Colors.RED}Error running the graph: {e}{Colors.RESET}")
        print(f"{Colors.YELLOW}💡 Make sure model provider credentials are configured.{Colors.RESET}\n")

    # ========================================================================
    # Explain what happened
    # ========================================================================
    print("\n=== How Multi-Agent Graphs Work ===")
    print("""
    1. SPECIALIZATION: Each agent has a specific role
       - Research Agent: Gathers facts
       - Writer Agent: Creates content
       - Editor Agent: Polishes output
    
    2. DETERMINISTIC EDGES: `GraphBuilder.add_edge()` declares dependencies.
       The SDK executes nodes in dependency order and automatically feeds
       each node's output to the nodes that depend on it - research -> writer
       -> editor - so you don't hand-write the plumbing between agents.
    
    3. STRUCTURED RESULT: `graph(...)` returns a GraphResult with
       `.status`, `.node_history`, and `.results[node_id]` for inspecting
       exactly what each agent produced and in what order.
    
    4. BENEFITS OVER HAND-ROLLED CHAINING:
       - Built-in execution/timeout limits (set_execution_timeout,
         set_node_timeout, set_max_node_executions)
       - Supports branching, fan-in/fan-out, conditional edges, and even
         cycles (feedback loops) - not just a straight line
       - Nodes can themselves be a Swarm, another Graph, or a remote
         A2AAgent - so this same pattern scales to distributed agents
    
    5. WHEN TO REACH FOR Swarm INSTEAD: if you don't know the right order
       ahead of time and want agents to autonomously hand off to each other
       based on the task, use `strands.multiagent.Swarm` (see
       swarm_team.py) instead of a fixed Graph.
    """)

    # ========================================================================
    # Interactive mode
    # ========================================================================
    print("\n=== Interactive Mode ===")
    print("Enter a topic for the team to create content about (type 'quit' to exit):\n")

    try:
        while True:
            topic = input(f"{Colors.CYAN}{Colors.BOLD}Topic: {Colors.RESET}").strip()
            if topic.lower() in ['quit', 'exit']:
                break
            if topic:
                try:
                    create_content(graph, topic)
                except Exception as e:
                    print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}👋 Goodbye! Thanks for using the Content Team.{Colors.RESET}")

if __name__ == "__main__":                                  # Guard clause - only runs when executed directly
    main()                                                  # Execute main function
