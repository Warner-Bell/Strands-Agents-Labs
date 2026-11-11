#!/usr/bin/env python3
"""
Lab 15: Plugins - Skills
============================
A single agent handling many capabilities (refund policy, shipping
lookups, technical troubleshooting, ...) tends to end up with one giant
system prompt containing instructions for everything, all the time. That
bloats the context window and confuses the model with unrelated
instructions on every single turn.

The `AgentSkills` plugin solves this with progressive disclosure:
lightweight metadata (name + description) for each skill is injected into
the system prompt so the agent knows what's *available*, and the full
instructions are only loaded on-demand when the agent decides a skill is
relevant to the current request.

This lab defines one skill - `refund-policy` (see
`skills/refund-policy/SKILL.md`) - and shows the agent activating it only
when a customer asks about a refund, not for unrelated questions.

Run from the /labs root directory:
    python lab-15-plugins-interventions/skills_agent.py
"""

from pathlib import Path

from dotenv import load_dotenv
from strands import Agent, AgentSkills

SKILLS_DIR = Path(__file__).parent / "skills"


class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    MAGENTA = '\033[95m'
    BOLD = '\033[1m'
    RESET = '\033[0m'


def main() -> None:
    load_dotenv()

    print("=== Lab 15: Plugins - Skills ===\n")

    # Point AgentSkills at the parent directory: it loads every child
    # directory that contains a SKILL.md file. Here that's just
    # "refund-policy", but you'd add more skill directories as the
    # agent's responsibilities grow, without touching the system prompt.
    skills_plugin = AgentSkills(skills=str(SKILLS_DIR))

    agent = Agent(
        system_prompt="You are a friendly customer support assistant.",
        plugins=[skills_plugin],
    )
    print(f"{Colors.GREEN}✅ Support agent ready with skills from: {SKILLS_DIR}{Colors.RESET}\n")

    queries = [
        ("Unrelated question (skill should NOT activate)",
         "What are your support hours?"),
        ("Refund question (skill SHOULD activate)",
         "I bought a laptop 45 days ago and it's defective. Can I get a refund?"),
    ]

    for label, query in queries:
        print(f"{Colors.CYAN}{label}{Colors.RESET}")
        print(f"Query: {query}")
        print("-" * 60)
        try:
            print(f"{Colors.GREEN}Agent: ", end="")
            agent(query)
            print(f"{Colors.RESET}\n")
        except Exception as e:
            print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")

    print("""
    💡 KEY TAKEAWAYS:
    - Only the skill's NAME and DESCRIPTION are in the system prompt at
      all times - the full refund-policy rules are loaded only when the
      agent calls the `skills` tool because it judged the request relevant.
    - Adding a second, third, or twentieth skill (shipping lookups,
      technical troubleshooting, ...) doesn't grow the system prompt -
      only the metadata list grows, which is cheap.
    - Skills can come from a single directory, a parent directory (loads
      all children), an HTTPS URL, or a programmatic `Skill(...)` object -
      see the plugin's `skills=` parameter.

    Next: run steering_agent.py in this lab to see just-in-time
    *behavioral* guidance (not reference knowledge) applied via the
    steering plugin.
    """)


if __name__ == "__main__":
    main()
