#!/usr/bin/env python3
"""
Lab 16: Snapshot-Based Session Management (RECOMMENDED)
==========================================================
This is the SDK's recommended session-persistence path for new agents.

There are two families of session manager in the SDK:

1. Message-log managers (`FileSessionManager` / `S3SessionManager`, shown
   in `session_agent.py`) persist each message individually to a
   repository layout. They work with single agents AND multi-agent
   orchestrators (Graph/Swarm).

2. Snapshot managers (`SnapshotSessionManager`, shown here) persist the
   WHOLE agent as one atomic, versioned blob on each lifecycle event,
   through the unified `Storage` primitive. The docs call this "the
   recommended path for new agents." It also mirrors the TypeScript SDK's
   session model, and it doubles as a checkpointing mechanism: in addition
   to a mutable "latest" snapshot (for crash/restart resume), you can have
   it append immutable, time-ordered snapshots you can restore to later.

   Caveat: `SnapshotSessionManager` is single-agent only. Attaching it to
   a Graph or Swarm raises NotImplementedError - use a message-log manager
   (FileSessionManager) for orchestrators.

Run this file TWICE from the /labs root directory to see persistence in
action - the second run restores everything the first run said:
    python lab-16-sessions-snapshots/snapshot_session_agent.py
    python lab-16-sessions-snapshots/snapshot_session_agent.py
"""

from pathlib import Path

from dotenv import load_dotenv
from strands import Agent
from strands.session import SnapshotSessionManager
from strands.storage import LocalFileStorage

SESSION_ID = "lab16-snapshot-session"
STORAGE_DIR = Path(__file__).parent / ".snapshot_sessions"


class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    BOLD = '\033[1m'
    RESET = '\033[0m'


def main() -> None:
    load_dotenv()

    print("=== Lab 16: Snapshot-Based Session Management (recommended) ===\n")

    # SnapshotSessionManager persists through the unified Storage layer.
    # LocalFileStorage(base_dir=...) writes blobs under that directory;
    # swap it for S3Storage in production - same manager, different backend.
    #
    # save_latest_on controls how often the mutable "latest" snapshot is
    # rewritten:
    #   "invocation" (default) - after each agent() call (good durability/IO balance)
    #   "message"              - after every message (most durable, most IO)
    #   "trigger"              - only when a snapshot_trigger fires / you call save_snapshot()
    session_manager = SnapshotSessionManager(
        SESSION_ID,
        storage=LocalFileStorage(base_dir=str(STORAGE_DIR)),
        save_latest_on="invocation",
    )

    agent = Agent(
        system_prompt="You are a helpful assistant with a persistent conversation history.",
        session_manager=session_manager,
    )

    is_first_run = len(agent.messages) == 0
    if is_first_run:
        print(f"{Colors.YELLOW}No prior snapshot found - this is a fresh conversation.{Colors.RESET}\n")
    else:
        print(f"{Colors.GREEN}Restored from latest snapshot with "
              f"{len(agent.messages)} prior messages.{Colors.RESET}\n")

    try:
        if is_first_run:
            print(f"{Colors.CYAN}Telling the agent something to remember for next run...{Colors.RESET}")
            agent("Remember: my project codename is Bluebird and I prefer metric units.")
        else:
            print(f"{Colors.CYAN}Asking the agent to recall from the previous run...{Colors.RESET}")
            agent("What is my project codename and unit preference? Answer from history alone.")
    except Exception as e:
        print(f"{Colors.RED}Error: {e}{Colors.RESET}")
        print(f"{Colors.YELLOW}💡 Make sure model provider credentials are configured. "
              f"The snapshot session was still created/restored above this point.{Colors.RESET}")

    print(f"\n{Colors.BLUE}Snapshots persisted under: {STORAGE_DIR}{Colors.RESET}")
    print(f"{Colors.BLUE}Total messages in this session so far: {len(agent.messages)}{Colors.RESET}")

    print("""
    💡 KEY TAKEAWAYS:
    - `SnapshotSessionManager` is the SDK's RECOMMENDED session path for
      new single-agent apps: it captures the whole agent as one atomic,
      versioned blob per lifecycle event rather than message-by-message.
    - It persists through the unified `Storage` primitive, so the same
      storage instance (LocalFileStorage here, S3Storage in production)
      can back sessions, memory, and other subsystems.
    - `save_latest_on` tunes durability vs. I/O ("invocation" | "message"
      | "trigger"). A `snapshot_trigger` callback can also append
      immutable, time-ordered checkpoints for time-travel restore -
      combining automatic persistence (this file) with the manual
      checkpointing shown in snapshot_agent.py.
    - IMPORTANT: single-agent only. For Graph/Swarm orchestrators, use the
      message-log `FileSessionManager` (see session_agent.py) instead -
      attaching SnapshotSessionManager to an orchestrator raises
      NotImplementedError.
    - Delete the .snapshot_sessions/ directory next to this file to reset.

    See session_agent.py for the older message-log `FileSessionManager`
    (still the right choice for multi-agent orchestrators), and
    snapshot_agent.py for MANUAL snapshots (checkpoint/rollback/branch)
    that you take and restore explicitly with agent.take_snapshot() /
    agent.load_snapshot().
    """)


if __name__ == "__main__":
    main()
