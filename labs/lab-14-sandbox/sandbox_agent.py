#!/usr/bin/env python3
"""
Lab 14: Sandboxed Execution
===============================
Agents are most useful when they can take real actions - run shell
commands, execute code, read/write files - but giving a model unrestricted
access to your host is a serious risk, especially once it can run
model-generated code.

The SDK's `Sandbox` abstraction solves this by keeping the agent's core
process (model calls, hooks, state) on your trusted infrastructure while
routing all execution (shell commands, code, file I/O) through a pluggable
backend - a Docker container, a remote SSH host, or a custom
implementation. When a sandbox is configured, the agent automatically
gets two tools: `sandbox_shell` and `sandbox_file_editor`.

This lab uses `DockerSandbox` against a container you start yourself, so
the agent never touches your host filesystem or shell directly.

Note: `Sandbox.execute()` / `Sandbox.write_text()` / `Sandbox.read_text()`
are async methods (they must be awaited), even though the agent's own
`agent(query)` call remains a plain synchronous call - the SDK handles the
async sandbox plumbing internally when a tool call needs it. Only code
that talks to the sandbox *directly* (outside the agent loop) needs to be
run inside `asyncio.run(...)`, as shown below.

Prerequisites (the base image has no /workspace directory by default,
so it must be created before -w/--workdir can target it):
    docker run -d --name agent-workspace python:3.12-slim sh -c "mkdir -p /workspace && sleep infinity"

Run from the /labs root directory:
    python lab-14-sandbox/sandbox_agent.py
"""

import asyncio
import subprocess
import sys

from dotenv import load_dotenv
from strands import Agent


class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

CONTAINER_NAME = "agent-workspace"


def container_is_running(name: str) -> bool:
    try:
        result = subprocess.run(
            ["docker", "inspect", "-f", "{{.State.Running}}", name],
            capture_output=True, text=True, timeout=10,
        )
        return result.returncode == 0 and result.stdout.strip() == "true"
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return False


def main() -> None:
    load_dotenv()

    print("=== Lab 14: Sandboxed Execution ===\n")

    if not container_is_running(CONTAINER_NAME):
        print(f"{Colors.YELLOW}⚠️  No running container named '{CONTAINER_NAME}' found.{Colors.RESET}")
        print("Start one before running this lab (the base image has no /workspace")
        print("directory by default, so it must be created before targeting it as -w):\n")
        print(f'  docker run -d --name {CONTAINER_NAME} python:3.12-slim sh -c "mkdir -p /workspace && sleep infinity"\n')
        print("This lab intentionally does NOT fall back to running commands on your")
        print("host - that would defeat the point of a sandbox. Exiting.")
        sys.exit(1)

    from strands.sandbox.docker import DockerSandbox

    sandbox = DockerSandbox(container=CONTAINER_NAME, working_dir="/workspace")

    agent = Agent(
        system_prompt="""
        You are a coding assistant that can run shell commands and edit
        files, but ONLY inside your sandboxed container. You never have
        access to the host machine.
        """,
        sandbox=sandbox,
    )
    print(f"{Colors.GREEN}✅ Agent ready with a Docker sandbox (container: {CONTAINER_NAME}){Colors.RESET}\n")
    print(f"{Colors.BLUE}Vended tools available: sandbox_shell, sandbox_file_editor{Colors.RESET}\n")

    # Seed an input file directly through the sandbox (not via the agent),
    # then let the agent operate on it - a common pattern for setting up
    # test fixtures around an agent run. write_text/execute are async, so
    # this direct (non-agent) sandbox access needs an event loop.
    asyncio.run(sandbox.write_text("/workspace/data.csv", "id,value\n1,42\n2,7\n3,15\n"))
    print(f"{Colors.CYAN}Seeded /workspace/data.csv directly via sandbox.write_text(){Colors.RESET}\n")

    queries = [
        "List the files in the current directory.",
        "Read data.csv, compute the sum of the 'value' column, and write "
        "the result to a new file called summary.txt in the same directory.",
        "Show me the contents of summary.txt to confirm it's correct.",
    ]

    for i, query in enumerate(queries, 1):
        print(f"{Colors.CYAN}Query {i}: {query}{Colors.RESET}")
        print("-" * 60)
        try:
            print(f"{Colors.GREEN}Agent: ", end="")
            agent(query)  # agent(...) itself stays sync - the SDK handles
            # the sandbox's async calls internally when tools need them.
            print(f"{Colors.RESET}\n")
        except Exception as e:
            print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")

    # Verify from outside the agent, directly through the sandbox, that
    # the file really was written inside the container - not on the host.
    result = asyncio.run(sandbox.execute("cat /workspace/summary.txt"))
    print(f"{Colors.BLUE}Verified directly via sandbox.execute(): {result.stdout.strip()}{Colors.RESET}")

    print("""
    💡 KEY TAKEAWAYS:
    - The agent's `sandbox_shell` and `sandbox_file_editor` tools were
      auto-vended just by passing `sandbox=DockerSandbox(...)` - no tool
      wiring required.
    - Every command and file operation ran inside the container - nothing
      touched this host's filesystem or shell.
    - You can drive the sandbox directly from your own code
      (`sandbox.write_text`, `sandbox.execute`) to seed fixtures or verify
      results before/after an agent run.
    - For remote execution instead of local Docker, swap in
      `from strands.sandbox.ssh import SshSandbox` with a `host` and
      `working_dir` - same tool-vending behavior, different backend.
    - To restrict what the agent's shell can do, register your own
      `sandbox_shell`-named tool (e.g. a read-only wrapper); the SDK skips
      vending its own version when a same-named tool is already present.
    """)


if __name__ == "__main__":
    main()
