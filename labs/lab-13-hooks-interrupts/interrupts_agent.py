#!/usr/bin/env python3
"""
Lab 13: Hooks & Interrupts (Interrupts part)
================================================
Interrupts build on hooks to support human-in-the-loop workflows: a hook
callback (or a tool) can pause the entire agent loop mid-execution and
hand control back to your code, which collects a human response and
resumes the agent from exactly where it stopped.

This is different from the guardrail-style hooks in `hooks_agent.py`,
which make an automatic decision (block/allow) without waiting for input.
Interrupts are for cases where only a human can make the call - e.g.
approving a destructive file operation.

Run from the /labs root directory:
    python lab-13-hooks-interrupts/interrupts_agent.py
"""

import json
from typing import Any

from dotenv import load_dotenv
from strands import Agent, tool
from strands.hooks import BeforeToolCallEvent, HookProvider, HookRegistry


class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    MAGENTA = '\033[95m'
    BOLD = '\033[1m'
    RESET = '\033[0m'


@tool
def delete_files(paths: list[str]) -> str:
    """Delete files at the given paths (simulated for this lab - no real
    filesystem access, so it's safe to approve during the demo)."""
    return f"Deleted (simulated): {', '.join(paths)}"


@tool
def inspect_files(paths: list[str]) -> str:
    """Inspect files at the given paths without deleting them (simulated)."""
    return f"Inspected (simulated): {', '.join(paths)}. All files appear normal."


class ApprovalHook(HookProvider):
    """Raises an interrupt before any `delete_files` call, pausing the
    agent loop until a human approves or denies it."""

    def __init__(self, app_name: str) -> None:
        self.app_name = app_name

    def register_hooks(self, registry: HookRegistry, **kwargs: Any) -> None:
        registry.add_callback(BeforeToolCallEvent, self.approve)

    def approve(self, event: BeforeToolCallEvent) -> None:
        if event.tool_use["name"] != "delete_files":
            return

        # event.interrupt() pauses the whole agent loop right here and
        # returns control to the caller. Execution resumes in this same
        # function, with `approval` holding whatever response the caller
        # eventually supplies for this specific interrupt.
        approval = event.interrupt(
            f"{self.app_name}-approval",
            reason={"paths": event.tool_use["input"]["paths"]},
        )
        if approval.lower() != "y":
            event.cancel_tool = "User denied permission to delete files"


def main() -> None:
    load_dotenv()

    print("=== Lab 13: Hooks & Interrupts (Interrupts part) ===\n")

    agent = Agent(
        hooks=[ApprovalHook("lab13")],
        system_prompt="You delete files the user asks you to remove, after tool-level approval.",
        tools=[delete_files, inspect_files],
        callback_handler=None,
    )

    paths = ["reports/2025-old-draft.txt", "tmp/cache.bin"]
    print(f"{Colors.CYAN}Asking the agent to delete: {paths}{Colors.RESET}\n")

    try:
        result = agent(f"Please delete these files: {paths}")

        # The interrupt/resume loop: keep responding to interrupts and
        # re-invoking the agent until it stops for a reason other than
        # 'interrupt' (e.g. 'end_turn').
        while result.stop_reason == "interrupt":
            responses = []
            for interrupt in result.interrupts:
                if interrupt.name == "lab13-approval":
                    print(f"{Colors.YELLOW}⏸  Agent paused - approval required.{Colors.RESET}")
                    paths_to_delete = interrupt.reason["paths"]
                    user_input = input(
                        f"{Colors.MAGENTA}Do you want to delete {paths_to_delete}? (y/N): {Colors.RESET}"
                    )
                    responses.append(
                        {
                            "interruptResponse": {
                                "interruptId": interrupt.id,
                                "response": user_input,
                            }
                        }
                    )
            # Resuming: pass the collected responses back into the agent.
            # The SDK routes each response to the interrupt() call that
            # raised it, and execution continues from that exact point in
            # the tool hook.
            result = agent(responses)

        print(f"\n{Colors.GREEN}Final message:{Colors.RESET}")
        print(json.dumps(result.message, indent=2))
    except Exception as e:
        print(f"{Colors.RED}Error: {e}{Colors.RESET}")
        print(f"{Colors.YELLOW}💡 Make sure model provider credentials are configured.{Colors.RESET}")
        return

    print("""
    💡 KEY TAKEAWAYS:
    - `event.interrupt(name, reason=...)` inside a hook pauses the ENTIRE
      agent loop, not just the current tool call - execution stops and
      `agent(...)` returns immediately with `stop_reason == "interrupt"`.
    - `result.interrupts` lists every pending interrupt, each with a
      stable `.id` you must echo back when responding.
    - Resuming is just calling the agent again with a list of
      `{"interruptResponse": {"interruptId": ..., "response": ...}}`
      dicts - no special "resume" API, and the loop above just repeats
      until `stop_reason` is no longer "interrupt".
    - Interrupts can also be raised on `BeforeToolsEvent` to approve an
      entire batch of tool calls at once, rather than one at a time.
    - For a ready-made version of this exact pattern, see the vended
      `HumanInTheLoop` intervention in lab-11-guardrails/README.md - it
      wraps this interrupt/resume loop so you don't write it by hand.
    """)


if __name__ == "__main__":
    main()
