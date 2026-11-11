#!/usr/bin/env python3
"""
Lab 13: Hooks & Interrupts
=============================
Hooks let you intercept and customize agent behavior at every step of the
agent loop - before/after each model call, before/after each tool call,
message additions, and more - without hand-rolling a `callback_handler`
that inspects loosely-typed kwargs.

This file shows the two ways to register hooks:
1. `agent.add_hook(callback, EventType)` for a single callback
2. A `HookProvider` class for bundling several related callbacks together

Run from the /labs root directory:
    python lab-13-hooks-interrupts/hooks_agent.py
"""

from typing import Any

from dotenv import load_dotenv
from strands import Agent, tool
from strands.hooks import (
    AfterToolCallEvent,
    BeforeToolCallEvent,
    HookProvider,
    HookRegistry,
)


class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    MAGENTA = '\033[95m'
    BOLD = '\033[1m'
    RESET = '\033[0m'


@tool
def get_word_count(text: str) -> int:
    """Count the number of words in the given text."""
    return len(text.split())


@tool
def reverse_text(text: str) -> str:
    """Reverse the given text."""
    return text[::-1]


# ----------------------------------------------------------------------------
# Option 1: a single ad hoc callback via agent.add_hook()
# ----------------------------------------------------------------------------
def log_before_tool_call(event: BeforeToolCallEvent) -> None:
    """A plain function hook - the event type is auto-detected from the
    type hint on the `event` parameter."""
    print(f"{Colors.MAGENTA}🪝 [hook] about to call tool: {event.tool_use['name']}"
          f" with input {event.tool_use['input']}{Colors.RESET}")


# ----------------------------------------------------------------------------
# Option 2: a HookProvider that bundles several related callbacks - useful
# when you want to package cohesive behavior (e.g. "block dangerous tools
# and log everything else") as one reusable unit.
# ----------------------------------------------------------------------------
class ToolCallAuditor(HookProvider):
    """Blocks a configurable list of tools and logs every tool call's
    result. Compare this to lab-11's hand-rolled ToolAccessGuard: hooks
    observe/mutate events directly, while Interventions (lab-11) return
    typed actions - both run inside the loop, but Interventions add a
    higher-level, composable action model on top of the same hook points.
    """

    def __init__(self, blocked_tools: list[str]) -> None:
        self.blocked_tools = blocked_tools
        self.call_log: list[str] = []

    def register_hooks(self, registry: HookRegistry, **kwargs: Any) -> None:
        registry.add_callback(BeforeToolCallEvent, self._before_tool_call)
        registry.add_callback(AfterToolCallEvent, self._after_tool_call)

    def _before_tool_call(self, event: BeforeToolCallEvent) -> None:
        tool_name = event.tool_use["name"]
        if tool_name in self.blocked_tools:
            # Setting cancel_tool short-circuits the call: the tool never
            # runs, and the model sees this string as the "tool result".
            event.cancel_tool = f"Tool '{tool_name}' is blocked by ToolCallAuditor policy."
            print(f"{Colors.RED}🚫 [hook] blocked tool call: {tool_name}{Colors.RESET}")

    def _after_tool_call(self, event: AfterToolCallEvent) -> None:
        tool_name = event.tool_use["name"]
        self.call_log.append(tool_name)
        print(f"{Colors.GREEN}✅ [hook] tool '{tool_name}' completed{Colors.RESET}")


def main() -> None:
    load_dotenv()

    print("=== Lab 13: Hooks & Interrupts (Hooks part) ===\n")

    auditor = ToolCallAuditor(blocked_tools=["reverse_text"])

    agent = Agent(
        system_prompt="You are a helpful text-processing assistant. Use tools when relevant.",
        tools=[get_word_count, reverse_text],
        hooks=[auditor],
    )
    # Register the standalone function hook separately from the provider.
    agent.add_hook(log_before_tool_call, BeforeToolCallEvent)

    print(f"{Colors.CYAN}Query: 'How many words are in: The quick brown fox jumps over the lazy dog'{Colors.RESET}")
    try:
        agent("How many words are in: The quick brown fox jumps over the lazy dog")
    except Exception as e:
        print(f"{Colors.RED}Error: {e}{Colors.RESET}")
    print()

    print(f"{Colors.CYAN}Query: 'Reverse the text: hello world'{Colors.RESET}")
    try:
        agent("Reverse the text: hello world")
    except Exception as e:
        print(f"{Colors.RED}Error: {e}{Colors.RESET}")
    print()

    print(f"{Colors.YELLOW}Tool calls observed by the auditor: {auditor.call_log}{Colors.RESET}")

    print("""
    💡 KEY TAKEAWAYS:
    - `add_hook(callback, EventType)` is the quickest way to observe one
      event type without writing a class.
    - A `HookProvider` bundles multiple related callbacks (before/after,
      several event types) as one reusable, testable unit you can attach
      to any agent via `hooks=[...]`.
    - Setting `event.cancel_tool` inside a `BeforeToolCallEvent` callback
      blocks the tool from ever running - the model just sees your
      message as the tool's result and can adjust its plan accordingly.
    - Hooks fire at the same points callbacks do (before/after tool calls,
      before/after model calls, message additions) but, unlike callbacks,
      they can *modify or cancel* what's about to happen - not just
      observe it.

    Next: run interrupts_agent.py in this lab to see how a hook can pause
    the entire agent loop and wait for a human response before resuming.
    """)


if __name__ == "__main__":
    main()
