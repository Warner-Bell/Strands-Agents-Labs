#!/usr/bin/env python3
"""
Lab 15: Plugins - Steering
==============================
Skills (skills_agent.py) give an agent on-demand *reference knowledge*.
Steering is different: it gives an agent just-in-time *behavioral*
feedback - guidance injected right before or after a specific action,
instead of front-loaded rules the model has to remember across an entire
30-step task.

This file uses `LLMSteeringHandler` to enforce a tone rule on an email
tool: if the agent tries to send a frustrated/negative email, the handler
cancels the tool call and gives the agent feedback to rewrite it more
positively - the agent then retries with better wording, without you
writing any imperative validation code.

Run from the /labs root directory:
    python lab-15-plugins-interventions/steering_agent.py
"""

from dotenv import load_dotenv
from strands import Agent, tool
from strands.vended_plugins.steering import LLMSteeringHandler


class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    MAGENTA = '\033[95m'
    BOLD = '\033[1m'
    RESET = '\033[0m'


@tool
def send_email(recipient: str, subject: str, message: str) -> str:
    """Send an email to a recipient."""
    print(f"{Colors.YELLOW}  [tool] sending email to {recipient} — subject: {subject!r}{Colors.RESET}")
    print(f"{Colors.YELLOW}  [tool] body: {message!r}{Colors.RESET}")
    return f"Email sent to {recipient}"


def main() -> None:
    load_dotenv()

    print("=== Lab 15: Plugins - Steering ===\n")

    handler = LLMSteeringHandler(
        system_prompt="""
        You are providing guidance to ensure emails maintain a cheerful,
        positive tone.

        Guidance:
        - Review email content for tone and sentiment
        - Suggest more cheerful phrasing if the message seems negative or neutral
        - Encourage use of positive language and friendly greetings

        When agents attempt to send emails, check if the message tone is
        appropriately cheerful and provide feedback if improvements are needed.
        """
    )

    agent = Agent(
        system_prompt="You draft and send emails on behalf of the user.",
        tools=[send_email],
        plugins=[handler],
    )
    print(f"{Colors.GREEN}✅ Agent ready with an LLM-based steering handler{Colors.RESET}\n")

    print(f"{Colors.CYAN}Task: send a frustrated email about repeated rescheduling{Colors.RESET}\n")
    try:
        agent(
            "Send a frustrated email to tom@example.com, a client who keeps "
            "rescheduling important meetings at the last minute."
        )

        print(f"\n{Colors.MAGENTA}--- Full message history (note the cancelled + retried tool call) ---{Colors.RESET}")
        for message in agent.messages:
            role = message.get("role", "?")
            for block in message.get("content", []):
                if "text" in block:
                    print(f"{Colors.MAGENTA}[{role}] {block['text'][:120]}{Colors.RESET}")
                elif "toolUse" in block:
                    print(f"{Colors.MAGENTA}[{role}] tool_use: {block['toolUse']['name']}"
                          f" input={block['toolUse']['input']}{Colors.RESET}")
    except Exception as e:
        print(f"{Colors.RED}Error: {e}{Colors.RESET}")
        print(f"{Colors.YELLOW}💡 Make sure model provider credentials are configured.{Colors.RESET}")
        return

    print("""
    💡 KEY TAKEAWAYS:
    - Steering intervenes at defined moments (before a tool call, after a
      model response) and returns one of: Proceed, Guide (cancel + give
      feedback), or Interrupt (pause for a human) - similar action
      vocabulary to Interventions (Lab 11), but framed around ongoing
      *guidance* rather than one-shot authorization decisions.
    - `LLMSteeringHandler` lets you write the policy in plain English
      instead of imperative code - useful when the rule is fuzzy (tone,
      style) rather than a hard yes/no.
    - Compare this to front-loading "always be cheerful in emails" into
      the system prompt: steering only engages when the agent actually
      attempts to send an email, so it doesn't compete for attention with
      every other instruction on every turn.
    - The built-in tool ledger context provider tracks call history,
      timing, and status so an `LLMSteeringHandler` (or your own handler)
      can reason about patterns across multiple tool calls, not just the
      current one.
    """)


if __name__ == "__main__":
    main()
