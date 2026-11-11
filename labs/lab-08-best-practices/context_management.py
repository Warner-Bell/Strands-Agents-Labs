#!/usr/bin/env python3
"""
Lab 8 (extension): Automatic Context Management
==================================================
One of the most common ways agents break in production is the context
window silently filling up over a long conversation: you hit token-limit
errors, latency and cost climb, and the model starts losing information
buried in the middle of a long history.

The SDK ships this as a one-line abstraction so you don't have to hand-wire
conversation managers, offloaders, and thresholds yourself:

    agent = Agent(context_manager="auto")

`"auto"` composes the two components that scored highest on Strands'
ContextBench evaluations:
  - SummarizingConversationManager (summary ratio 0.3, compresses at 85%
    context usage): folds older messages into structured summaries before
    the window fills, instead of dropping them.
  - ContextOffloader plugin (max ~1,500 result tokens inline, 750-token
    preview): intercepts large tool results, stores them externally, and
    leaves a truncated preview plus a `retrieve_offloaded_content` tool so
    the agent can fetch the full thing on demand.

Strands' own benchmarks on code-investigation tasks reported ~55% lower
token cost AND higher accuracy versus no context management - the winning
config ships as the default so you don't tune thresholds by hand.

There's also `context_manager="agentic"`, which hands compression control
to the MODEL: it sees a <context-status> telemetry block each turn and
gets summarize_context / truncate_context / pin_context tools to manage
its own working memory. Use "auto" for most agents; reach for "agentic"
when per-message relevance judgment is worth the extra tokens the model
spends reading telemetry and calling those tools.

Run from the /labs root directory:
    python lab-08-best-practices/context_management.py
"""

from dotenv import load_dotenv
from strands import Agent
from strands.agent.conversation_manager import SlidingWindowConversationManager


class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    BOLD = '\033[1m'
    RESET = '\033[0m'


def main() -> None:
    load_dotenv()

    print("=== Lab 8 Extension: Automatic Context Management ===\n")

    # 1) The recommended default for most multi-turn agents. One line wires
    #    up summarization + tool-result offloading with tuned defaults.
    auto_agent = Agent(context_manager="auto")
    print(f"{Colors.GREEN}✅ Agent(context_manager=\"auto\") constructed - "
          f"summarization + offloading wired up automatically.{Colors.RESET}")

    # 2) Agentic mode: the model manages its own context via tools.
    agentic_agent = Agent(context_manager="agentic")
    print(f"{Colors.GREEN}✅ Agent(context_manager=\"agentic\") constructed - "
          f"model gets summarize/truncate/pin tools + usage telemetry.{Colors.RESET}")

    # 3) Your explicit settings still win. If you pass your own
    #    conversation_manager, it REPLACES the auto-composed summarizer,
    #    but the ContextOffloader plugin is still added for you.
    custom_agent = Agent(
        context_manager="auto",
        conversation_manager=SlidingWindowConversationManager(window_size=30),
    )
    print(f"{Colors.GREEN}✅ Agent(context_manager=\"auto\", conversation_manager=...) "
          f"constructed - your manager is used, offloader still added.{Colors.RESET}\n")

    print(f"{Colors.CYAN}Sending a query to the auto-managed agent...{Colors.RESET}")
    try:
        auto_agent("In one sentence, why does context management matter for long-running agents?")
        print()
    except Exception as e:
        print(f"{Colors.RED}Error: {e}{Colors.RESET}")
        print(f"{Colors.YELLOW}💡 Make sure model provider credentials are configured. "
              f"(All three agents above were still constructed successfully.){Colors.RESET}\n")

    print("""
    💡 KEY TAKEAWAYS:
    - `Agent(context_manager="auto")` is the recommended one-liner for most
      multi-turn agents: it summarizes old messages (rather than dropping
      them) and offloads large tool results, cutting token cost while
      improving accuracy on long tasks - no thresholds to tune.
    - `Agent(context_manager="agentic")` hands control to the model, which
      sees a <context-status> block and calls summarize_context /
      truncate_context / pin_context to manage its own working memory.
      Trades tokens for per-message relevance judgment.
    - Your explicit config takes precedence: a custom conversation_manager
      replaces the auto summarizer (offloader still added); an existing
      ContextOffloader in your plugins list is left as-is (no duplicate).
    - Caveat: setting context_manager with a STATEFUL model (one that keeps
      conversation state server-side) raises a ValueError - stateful models
      manage their own context.
    - For durable offloaded content across restarts (when combined with
      session management), configure an explicit ContextOffloader with
      FileStorage or S3Storage instead of the default in-memory storage.
    """)


if __name__ == "__main__":
    main()
