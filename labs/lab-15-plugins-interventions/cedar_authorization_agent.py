#!/usr/bin/env python3
"""
Lab 15: Interventions - Cedar Policy-Based Authorization
=============================================================
`interventions_guardrails.py` in Lab 11 shows how to write a custom
InterventionHandler by hand. This file shows a *vended* one:
`CedarAuthorization`, which evaluates declarative Cedar policies before
each tool call - giving you role-based, identity-aware access control
without writing any Python authorization logic yourself.

Cedar concepts map onto agent tool calls like this:

    Principal -> the calling user's identity
    Action    -> the tool name
    Resource  -> (usually unconstrained - "the agent")
    Context   -> tool arguments + invocation metadata (e.g. role)

The design is fail-closed / default-deny: if no `permit` statement
matches a tool call, it's denied automatically, and if the principal's
identity can't be resolved, EVERY tool call is denied.

Run from the /labs root directory:
    python lab-15-plugins-interventions/cedar_authorization_agent.py
"""

from dotenv import load_dotenv
from strands import Agent, tool
from strands.vended_interventions.cedar import CedarAuthorization


class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    MAGENTA = '\033[95m'
    BOLD = '\033[1m'
    RESET = '\033[0m'


@tool
def search(query: str) -> str:
    """Search for information."""
    return f"Results for: {query}"


@tool
def delete_record(record_id: str) -> str:
    """Delete a record by ID."""
    return f"Deleted record {record_id}"


def build_cedar_intervention() -> CedarAuthorization:
    # Role-based policy: admins can use any tool; analysts can only search.
    policies = """
      permit(principal, action, resource)
      when { context.session.role == "admin" };

      permit(
        principal,
        action == Action::"search",
        resource
      )
      when { context.session.role == "analyst" };
    """

    return CedarAuthorization(
        policies=policies,
        # Extract the calling user's identity from invocation_state.
        principal_resolver=lambda state: (
            {"type": "User", "id": state["user_id"]}
            if state.get("user_id")
            else None
        ),
        # Forward the caller's role into Cedar's evaluation context.
        context_enricher=lambda ctx: {
            "role": ctx["invocation_state"].get("role", "none"),
        },
    )


def run_as(agent: Agent, user_id: str, role: str, prompt: str) -> None:
    print(f"{Colors.CYAN}--- {user_id} ({role}) ---{Colors.RESET}")
    print(f"Request: {prompt}")
    try:
        agent(prompt, invocation_state={"user_id": user_id, "role": role})
    except Exception as e:
        print(f"{Colors.RED}Error: {e}{Colors.RESET}")
    print()


def main() -> None:
    load_dotenv()

    print("=== Lab 15: Interventions - Cedar Authorization ===\n")

    cedar = build_cedar_intervention()
    agent = Agent(
        system_prompt="You are an internal tools assistant.",
        tools=[search, delete_record],
        interventions=[cedar],
    )
    print(f"{Colors.GREEN}✅ Agent ready with role-based Cedar authorization{Colors.RESET}\n")

    # Admin: any tool is permitted
    run_as(agent, user_id="alice", role="admin", prompt="Delete record 42")

    # Analyst: search is permitted, delete is denied by policy (agent
    # receives a denial explanation and should decline gracefully)
    run_as(agent, user_id="bob", role="analyst", prompt="Delete record 42")
    run_as(agent, user_id="bob", role="analyst", prompt="Search for quarterly reports")

    print("""
    💡 KEY TAKEAWAYS:
    - Policies are declarative Cedar text, not Python `if` statements -
      the same policy language AWS uses for Cedar-based authorization
      elsewhere, so it's auditable and testable independent of agent code.
    - Default-deny: a tool with no matching `permit` is blocked
      automatically. You don't have to remember to deny anything.
    - Fail-closed identity: if `principal_resolver` returns None (no
      identity), ALL tool calls are denied for that request - there's no
      silent "allow by default" failure mode.
    - `context.session.call_count` is also available in policies, so you
      can rate-limit a tool (e.g. "permit send_email only when
      call_count < 3") without writing custom counting logic.
    - Compare to `ToolAccessGuard` in Lab 11's `interventions_guardrails.py`:
      that's a hand-written, all-or-nothing per-tool block list.
      `CedarAuthorization` gives you the same enforcement point but with
      role-based, declarative, identity-aware policy instead.
    """)


if __name__ == "__main__":
    main()
