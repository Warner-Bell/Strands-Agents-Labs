#!/usr/bin/env python3
"""
Lab 9 (extension): Native Strands Memory
==========================================
The original `memory_agent.py` in this lab uses `strands_tools.mem0_memory`,
a community tool backed by the third-party `mem0` library. As of the 2026
SDK, Strands also ships a first-class, native memory subsystem in
`strands.memory` that doesn't require any third-party memory backend to get
started: `MemoryManager` + `TestMemoryStore` gives an agent persistent,
zero-setup memory in a couple of lines, with recall, automatic prompt
injection, and (optionally) automatic extraction of facts from the
conversation - no explicit "remember this" tool call required.

Use this file to compare the native approach against `memory_agent.py`'s
mem0-based approach.

The SDK ships three native memory stores you can drop into a
`MemoryManager`, all behind the same interface:
  - `TestMemoryStore`          - zero-setup, single JSON file (this demo)
  - `FileMemoryStore`          - markdown files via the unified Storage
                                 layer (shown in the FILE_MEMORY_STORE
                                 example below); good for human-readable,
                                 diffable, local/persistent memory
  - `BedrockKnowledgeBaseStore` - managed, semantic (vector) search for
                                  production (see the comment near the end)

Run from the /labs root directory:
    python lab-09-memory-persistence/memory_native.py
"""

from dotenv import load_dotenv
from strands import Agent
from strands.memory import MemoryManager
from strands.vended_memory_stores.test_memory_store import TestMemoryStore


class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    BOLD = '\033[1m'
    RESET = '\033[0m'


def demo_file_memory_store() -> None:
    """Show FileMemoryStore, which writes each memory as a markdown file
    through the unified Storage layer - so you can open/diff the memories
    on disk. This runs the store's add/search directly (no model call), so
    it works even without model credentials configured."""
    import asyncio

    from strands.vended_memory_stores.file_memory_store import FileMemoryStore

    print("=== FILE_MEMORY_STORE demo (direct add/search, no model needed) ===")
    store = FileMemoryStore(name="lab09-file-memory")

    async def run() -> None:
        # add() and search() are async on the MemoryStore interface.
        await store.add("User preferences\n- prefers dark mode\n- lives in Seattle")
        await store.add("Project facts\n- codename Bluebird\n- uses metric units")
        results = await store.search("where does the user live?")
        print(f"{Colors.BLUE}Search 'where does the user live?' -> "
              f"{len(results)} result(s):{Colors.RESET}")
        for entry in results:
            first_line = entry.content.splitlines()[0] if entry.content else "(empty)"
            print(f"{Colors.BLUE}  - {first_line}{Colors.RESET}")

    try:
        asyncio.run(run())
        print(f"{Colors.GREEN}✅ Memories written as markdown under "
              f"./.strands/memory/lab09-file-memory/{Colors.RESET}\n")
    except Exception as e:
        print(f"{Colors.RED}FileMemoryStore demo failed: {e}{Colors.RESET}\n")


def main():
    load_dotenv()

    print("=== Lab 9 Extension: Native Strands Memory ===\n")

    # First, a no-credentials-required demo of FileMemoryStore's storage
    # mechanics (direct add/search). The agent-driven demo below needs a
    # model provider configured.
    demo_file_memory_store()

    # TestMemoryStore is a zero-setup MemoryStore backed by a local JSON
    # file. It persists to ~/.strands/memory/<name>.json by default, so the
    # agent remembers across process restarts with no cloud account and no
    # vector database - unlike mem0_memory, which typically needs a vector
    # store (e.g. OpenSearch) in production.
    store = TestMemoryStore(
        name="demo_user_notes",
        description="Personal notes and preferences about the demo user.",
        writable=True,
        # Automatically distill facts from the conversation every few turns,
        # without the model needing to call a tool to save anything:
        extraction=True,
    )

    memory_manager = MemoryManager(
        stores=[store],
        # Recall (search_memory) is registered automatically. Opting into
        # add_tool_config also lets the *agent* decide to save something
        # explicitly, in addition to automatic extraction above.
        add_tool_config=True,
    )

    print(f"{Colors.MAGENTA}Memory store: {store.name} (persisted to disk){Colors.RESET}")

    system_prompt = """
    You are a helpful personal assistant with long-term memory.

    You have access to memory tools:
    - search_memory: look up things you remember about the user
    - add_memory: explicitly save something the user asked you to remember

    Relevant memories are also automatically added to your context before
    you respond, so you don't always need to call search_memory yourself -
    but do call it when you want to double check something specific.
    """

    memory_agent = Agent(
        system_prompt=system_prompt,
        memory_manager=memory_manager,
    )
    print(f"{Colors.GREEN}✅ Native memory agent ready!{Colors.RESET}\n")

    demo_interactions = [
        "Remember that my name is Priya and I'm a product manager",
        "I prefer concise, bullet-pointed answers",
        "What do you know about me?",
    ]

    print("=== Memory Demonstration ===\n")
    for i, interaction in enumerate(demo_interactions, 1):
        print(f"{Colors.CYAN}Demo {i}: {interaction}{Colors.RESET}")
        print("-" * 50)
        try:
            print(f"{Colors.GREEN}Agent: ", end="")
            memory_agent(interaction)
            print(f"{Colors.RESET}\n")
        except Exception as e:
            print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")

    print("=== The Three Native Memory Stores ===")
    print("""
    All three implement the same MemoryStore interface, so swapping between
    them is a one-line change to how you construct the store:

    1) TestMemoryStore (used above) - a single JSON file, zero setup.
       Best for prototyping and tests.
           from strands.vended_memory_stores.test_memory_store import TestMemoryStore
           store = TestMemoryStore(name="notes", writable=True, extraction=True)

    2) FileMemoryStore - stores each memory as a human-readable MARKDOWN
       file under a memory/<name>/ namespace, through the unified Storage
       layer (defaults to LocalFileStorage -> ./.strands/memory/<name>/).
       Filenames are derived from each memory's first line; adding new
       facts under an existing heading appends rather than overwriting.
       Good when you want memory you can open, read, diff, and commit.
           from strands.vended_memory_stores.file_memory_store import FileMemoryStore
           store = FileMemoryStore(name="agent-memory")
           agent = Agent(memory_manager=MemoryManager(stores=[store]))

    3) BedrockKnowledgeBaseStore - managed, semantic (vector) search for
       production-grade recall over large corpora:
           from strands.vended_memory_stores import BedrockKnowledgeBaseStore
           store = BedrockKnowledgeBaseStore(
               name="preferences",
               writable=True,
               extraction=True,
               config={
                   "knowledge_base_id": "KB123",
                   "data_source_type": "CUSTOM",
                   "data_source_id": "DS456",
               },
           )

    === How Native Memory Differs From mem0_memory ===
    📝 mem0_memory (memory_agent.py):
       - Community tool from strands-agents-tools
       - The agent must explicitly call the tool with action="store"/"retrieve"/"list"
       - Typically backed by mem0's own vector store (e.g. OpenSearch) in production

    🧠 strands.memory (this file):
       - First-class SDK subsystem: MemoryManager + a MemoryStore
       - Recall + prompt injection are on by default once you attach a store
       - Extraction (turning conversation into memories) is opt-in and automatic -
         no explicit "remember this" tool call required
    """)

    print("\n=== Interactive Mode ===")
    print("Chat with your memory-enabled agent! Type 'quit' to exit.\n")

    try:
        while True:
            user_input = input(f"{Colors.CYAN}{Colors.BOLD}You: {Colors.RESET}").strip()
            if user_input.lower() in ['quit', 'exit']:
                break
            if not user_input:
                continue
            try:
                print(f"\n{Colors.GREEN}Agent: ", end="")
                memory_agent(user_input)
                print(f"{Colors.RESET}\n")
            except Exception as e:
                print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}👋 Goodbye! Your memories are saved to disk.{Colors.RESET}")


if __name__ == "__main__":
    main()
