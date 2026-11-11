#!/usr/bin/env python3
"""
Lab 16: Message-Log Session Management (FileSessionManager)
==============================================================
Without persistence, every conversation starts from zero the moment your
process restarts - even though Lab 9's memory features can recall facts
*about the user*, the agent's actual conversation history and internal
state don't survive a restart on their own.

`FileSessionManager` (or `S3SessionManager` for production) is the
MESSAGE-LOG family of session manager: it persists each message
individually to a repository layout. Attach it to an `Agent` and every
message and piece of state is automatically captured and restored across
restarts - no manual save/load code required.

WHICH SESSION MANAGER SHOULD YOU USE?
- For a NEW SINGLE agent, the SDK recommends `SnapshotSessionManager`
  instead (see snapshot_session_agent.py) - it captures the whole agent
  as one atomic versioned blob and doubles as a checkpointing mechanism.
- For MULTI-AGENT orchestrators (Graph/Swarm), use the message-log
  `FileSessionManager` shown here - SnapshotSessionManager is single-agent
  only and raises NotImplementedError on an orchestrator.

Run this file TWICE from the /labs root directory to see persistence in
action:
    python lab-16-sessions-snapshots/session_agent.py
    python lab-16-sessions-snapshots/session_agent.py
"""

from pathlib import Path

from dotenv import load_dotenv
from strands import Agent
from strands.session.file_session_manager import FileSessionManager

SESSION_ID = "lab16-demo-session"
STORAGE_DIR = Path(__file__).parent / ".sessions"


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

    print("=== Lab 16: Session Management ===\n")

    session_manager = FileSessionManager(
        session_id=SESSION_ID,
        storage_dir=str(STORAGE_DIR),
    )

    agent = Agent(
        system_prompt="You are a helpful assistant with a persistent conversation history.",
        session_manager=session_manager,
    )

    is_first_run = len(agent.messages) == 0
    if is_first_run:
        print(f"{Colors.YELLOW}No prior session found - this is a fresh conversation.{Colors.RESET}\n")
    else:
        print(f"{Colors.GREEN}Restored session '{SESSION_ID}' with {len(agent.messages)} prior messages.{Colors.RESET}\n")

    try:
        if is_first_run:
            print(f"{Colors.CYAN}Telling the agent something to remember for next run...{Colors.RESET}")
            agent("Remember: my favorite programming language is Python, and I'm building a Strands training lab.")
        else:
            print(f"{Colors.CYAN}Asking the agent to recall from the previous run...{Colors.RESET}")
            agent("What did I tell you about myself last time? Answer from conversation history alone.")
    except Exception as e:
        print(f"{Colors.RED}Error: {e}{Colors.RESET}")
        print(f"{Colors.YELLOW}💡 Make sure model provider credentials are configured. "
              f"The session was still created/restored above this point.{Colors.RESET}")

    print(f"\n{Colors.BLUE}Session persisted to: {STORAGE_DIR / SESSION_ID}{Colors.RESET}")
    print(f"{Colors.BLUE}Total messages in this session so far: {len(agent.messages)}{Colors.RESET}")

    print("""
    💡 KEY TAKEAWAYS:
    - `session_manager=FileSessionManager(session_id=..., storage_dir=...)`
      is the only change needed - messages and state are captured and
      restored automatically at the right lifecycle points.
    - This is the MESSAGE-LOG family (each message persisted individually).
      For a new SINGLE agent, prefer `SnapshotSessionManager`
      (snapshot_session_agent.py); reach for FileSessionManager when you
      need to persist a MULTI-AGENT Graph/Swarm orchestrator, which the
      snapshot manager does not support.
    - Run this script again (same session_id) and the agent picks up
      right where it left off, with zero manual save/load code.
    - Swap `FileSessionManager` for `S3SessionManager` for production /
      distributed deployments - same Agent-level API, different backend.
    - This is different from Lab 9's memory: sessions restore the exact
      conversation transcript and internal agent state; memory extracts
      and recalls *facts* independent of any specific conversation.
    - Delete the .sessions/ directory next to this file to reset and
      start a fresh conversation.

    Next: run snapshot_session_agent.py for the recommended
    `SnapshotSessionManager`, or snapshot_agent.py for MANUAL snapshots
    (checkpointing, branching, undo) that you take and restore explicitly.
    """)


if __name__ == "__main__":
    main()
