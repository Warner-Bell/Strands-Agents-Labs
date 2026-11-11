#!/usr/bin/env python3
"""
Lab 16: Snapshots (Checkpointing, Undo, Branching)
=======================================================
`session_agent.py` in this lab shows *automatic* persistence via
`FileSessionManager` - hands-off, but you don't control exactly when a
save happens. Snapshots give you the opposite: full manual control over
when to capture state and what to include, which is exactly what you want
for checkpointing before a risky step, rolling back a bad result, or
branching a conversation into two alternative continuations.

Run from the /labs root directory:
    python lab-16-sessions-snapshots/snapshot_agent.py
"""

from dotenv import load_dotenv
from strands import Agent


class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    MAGENTA = '\033[95m'
    BLUE = '\033[94m'
    BOLD = '\033[1m'
    RESET = '\033[0m'


def demo_checkpoint_and_rollback() -> None:
    print(f"{Colors.CYAN}{Colors.BOLD}--- Demo 1: Checkpoint & Rollback ---{Colors.RESET}\n")

    agent = Agent(system_prompt="You are a research assistant.")

    agent("Research the latest trends in AI agents in one short paragraph.")
    checkpoint_1 = agent.take_snapshot(preset="session")
    print(f"{Colors.GREEN}✅ Checkpoint 1 taken after research step "
          f"({len(agent.messages)} messages).{Colors.RESET}")

    agent("Now analyze the key themes and summarize them poorly on purpose, "
          "using only one vague sentence.")
    print(f"{Colors.YELLOW}(Simulated a low-quality analysis step - {len(agent.messages)} messages now.){Colors.RESET}")

    # Roll back to checkpoint_1 - the poor analysis step is discarded.
    agent.load_snapshot(checkpoint_1)
    print(f"{Colors.MAGENTA}⏪ Rolled back to checkpoint 1 "
          f"({len(agent.messages)} messages).{Colors.RESET}")

    print(f"\n{Colors.CYAN}Retrying with a better-specified request:{Colors.RESET}")
    agent("Focus specifically on multi-agent systems and summarize in 2-3 sentences.")
    print()


def demo_branching() -> None:
    print(f"{Colors.CYAN}{Colors.BOLD}--- Demo 2: Branching Conversations ---{Colors.RESET}\n")

    agent = Agent(system_prompt="You are a creative writer.")

    agent("Write one opening sentence of a mystery novel.")
    branch_point = agent.take_snapshot(
        preset="session",
        app_data={"snapshot_label": "branch point: after opening sentence"},
    )
    print(f"{Colors.GREEN}✅ Branch point captured: {branch_point.app_data['snapshot_label']}{Colors.RESET}\n")

    print(f"{Colors.CYAN}Branch A: formal tone{Colors.RESET}")
    agent("Continue in a formal, academic tone, one more sentence.")
    formal_snapshot = agent.take_snapshot(preset="session")
    print()

    # Rewind to the branch point before trying the alternative continuation.
    agent.load_snapshot(branch_point)
    print(f"{Colors.CYAN}Branch B: casual tone (rewound to branch point first){Colors.RESET}")
    agent("Continue in a casual, conversational tone, one more sentence.")
    casual_snapshot = agent.take_snapshot(preset="session")
    print()

    print(f"{Colors.BLUE}Both branches captured independently - "
          f"formal has {len(formal_snapshot.data['messages'])} messages, "
          f"casual has {len(casual_snapshot.data['messages'])} messages, "
          f"both starting from the same branch point.{Colors.RESET}")


def demo_serialize_to_disk() -> None:
    print(f"\n{Colors.CYAN}{Colors.BOLD}--- Demo 3: Serializing a Snapshot to Disk ---{Colors.RESET}\n")
    import json

    from strands import Snapshot

    agent = Agent(system_prompt="You are a helpful assistant.")
    agent("Say hello in one short sentence.")

    snapshot = agent.take_snapshot(preset="session")
    snapshot_path = "lab16_snapshot.json"
    with open(snapshot_path, "w") as f:
        json.dump(snapshot.to_dict(), f, indent=2)
    print(f"{Colors.GREEN}✅ Snapshot written to {snapshot_path}{Colors.RESET}")

    # Reload it into a brand-new agent instance, as if in a new process.
    with open(snapshot_path, "r") as f:
        restored_snapshot = Snapshot.from_dict(json.load(f))

    new_agent = Agent(system_prompt="You are a helpful assistant.")
    new_agent.load_snapshot(restored_snapshot)
    print(f"{Colors.GREEN}✅ Restored into a NEW Agent instance - "
          f"{len(new_agent.messages)} message(s) recovered from disk.{Colors.RESET}")


def main() -> None:
    load_dotenv()
    print("=== Lab 16: Snapshots ===\n")

    # Each demo makes real model calls (a snapshot's `messages` field only
    # means something once there's real conversation content to capture),
    # so a missing/invalid model credential surfaces here rather than
    # earlier - wrap each demo so one failure doesn't hide the others.
    for demo in (demo_checkpoint_and_rollback, demo_branching, demo_serialize_to_disk):
        try:
            demo()
        except Exception as e:
            print(f"{Colors.YELLOW}⚠️  {demo.__name__} failed: {e}{Colors.RESET}")
            print(f"{Colors.YELLOW}💡 Make sure model provider credentials are configured.{Colors.RESET}\n")

    print("""

    💡 KEY TAKEAWAYS:
    - `agent.take_snapshot(preset="session")` captures messages, state,
      conversation_manager_state, interrupt_state, and model_state as one
      JSON-serializable object.
    - `agent.load_snapshot(snapshot)` restores exactly those fields; any
      field NOT included in the snapshot is left as-is on the agent.
    - Snapshots are plain data - you own persistence (file, DB, S3, ...);
      Session Management (session_agent.py) automates persistence for
      you but gives up manual control over save points.
    - `app_data` lets you attach your own metadata (labels, workflow step,
      user info) to a snapshot without Strands reading or modifying it.
    - Use `include=[...]` / `exclude=[...]` instead of (or alongside) a
      preset for fine-grained control, e.g. `preset="session",
      exclude=["interrupt_state"]`.
    """)


if __name__ == "__main__":
    main()
