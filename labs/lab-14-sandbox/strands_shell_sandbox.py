#!/usr/bin/env python3
"""
Lab 14 (extension): Strands Shell
====================================
`sandbox_agent.py` in this lab uses `DockerSandbox` - it runs the agent's
commands inside a real Docker container via `docker exec`. That's robust
and OS-level isolated, but it requires Docker to be installed and a
container to be running.

Strands Shell is a *different*, lighter-weight approach shipped as its own
package (`strands-shell`). It's a Bourne-compatible shell that runs
entirely IN-PROCESS - it ships grep, sed, jq, curl, find, and dozens of
other commands without ever calling fork/exec or making raw syscalls, with
sub-millisecond startup and no container needed. You declare exactly what
the agent can reach (bound directories, allowlisted URLs, per-URL injected
credentials); everything else stays invisible to it.

Three surfaces are available:
  - MCP server:  `uvx strands-shell --mcp` (works with ANY MCP-speaking
                 agent framework, including a Strands agent via MCPClient -
                 see Lab 10 - giving it four tools: shell, read_file,
                 write_file, list_dir). No code in your language required.
  - Python API:  `import strands_shell` (shown below)
  - Node.js API: `@strands-agents/shell`

This file demonstrates the Python API directly (driving the sandbox from
your own code), which needs no model credentials to run.

Install:
    pip install strands-shell

Run from the /labs root directory:
    python lab-14-sandbox/strands_shell_sandbox.py
"""

import sys


class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    BOLD = '\033[1m'
    RESET = '\033[0m'


def main() -> None:
    print("=== Lab 14 Extension: Strands Shell (in-process sandbox) ===\n")

    try:
        import strands_shell
    except ImportError:
        print(f"{Colors.YELLOW}⚠️  strands-shell is not installed.{Colors.RESET}")
        print("Install it with:\n")
        print("  pip install strands-shell\n")
        print("Then re-run this file. (It's a separate package from")
        print("strands-agents - it doesn't ship with the core SDK.)")
        sys.exit(1)

    # Bind a host directory into the sandbox. Only bound paths exist inside;
    # the agent can't see your home dir, credentials, or anything else.
    # mode="copy" copies the contents in (changes don't touch the host);
    # use a direct bind if you want writes to pass through.
    import tempfile
    import os

    with tempfile.TemporaryDirectory() as host_dir:
        # Seed a file on the host side so we can see it appear in the sandbox.
        with open(os.path.join(host_dir, "notes.txt"), "w") as f:
            f.write("TODO: wire up billing\nTODO: add retries\ndone: ship docs\n")

        shell = strands_shell.Shell(
            binds=[strands_shell.Bind(host_dir, "/workspace", mode="copy")],
            # allowed_urls=["https://api.example.com/"],  # network allowlist
            # credentials=[strands_shell.Cred("https://api.example.com/", env_var="API_TOKEN")],
        )
        print(f"{Colors.GREEN}✅ In-process shell created with /workspace bound "
              f"(host dir copied in).{Colors.RESET}\n")

        # run() returns an Output(stdout, stderr, status). It does NOT raise
        # on non-zero exit - check .status instead.
        print(f"{Colors.CYAN}$ grep -rn TODO /workspace{Colors.RESET}")
        result = shell.run("grep -rn TODO /workspace")
        print(result.stdout)
        print(f"{Colors.BLUE}(exit status: {result.status}){Colors.RESET}\n")

        # State carries across calls (cwd, env vars persist between run()s).
        print(f"{Colors.CYAN}$ cd /workspace && export TAG=demo{Colors.RESET}")
        shell.run("cd /workspace && export TAG=demo")
        print(f"{Colors.CYAN}$ echo $TAG in $(pwd){Colors.RESET}")
        result = shell.run("echo $TAG in $(pwd)")
        print(result.stdout)

        # Direct file I/O (bytes), without going through a shell command -
        # useful for seeding inputs / collecting results from your own code.
        shell.write_file("/workspace/result.txt", b"analysis complete\n")
        data = shell.read_file("/workspace/result.txt")
        print(f"{Colors.BLUE}read_file(/workspace/result.txt) -> "
              f"{data.decode().strip()!r}{Colors.RESET}")

    print(f"""
    💡 KEY TAKEAWAYS:
    - Strands Shell is a SEPARATE package ({Colors.BOLD}pip install strands-shell{Colors.RESET})
      from the core SDK's `DockerSandbox`/`SshSandbox`. It's an in-process,
      Bourne-compatible shell with sub-millisecond startup and no container
      or remote host required.
    - Isolation is declarative: only bound directories exist inside the
      sandbox; network defaults to blocking private ranges; secrets are
      injected per-URL at request time so the agent never holds them.
    - `run()` returns Output(stdout, stderr, status) and does NOT raise on
      non-zero exit - branch on `.status`. State (cwd, env) carries across
      calls.
    - To hand it to an agent with zero binding code, run it as an MCP
      server ({Colors.BOLD}uvx strands-shell --mcp{Colors.RESET}) and connect a Strands agent to it
      via MCPClient (Lab 10) - the agent gets shell/read_file/write_file/
      list_dir tools.

    WHEN TO USE WHICH (vs. sandbox_agent.py's DockerSandbox):
    - Strands Shell: fast, lightweight, no Docker; great default for giving
      an agent safe filesystem/command/HTTP access, and it layers cleanly
      into deploy environments like AgentCore Runtime's isolated microVM.
    - DockerSandbox / SshSandbox: when you specifically need OS-level
      container isolation or execution on a remote host.
    """)


if __name__ == "__main__":
    main()
