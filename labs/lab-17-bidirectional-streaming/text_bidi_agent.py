#!/usr/bin/env python3
"""
Lab 17: Bidirectional Streaming - Text-Only Demo
=====================================================
Every previous lab in this platform uses the standard `Agent`: a
request-response pattern - you call `agent(prompt)`, it runs the full
agent loop, and returns. That's the right model for chatbots, CLI tools,
and API endpoints.

`BidiAgent` (promoted out of `strands.experimental` in SDK 1.58) is a different
architecture entirely: a *persistent* connection that streams audio and/or
text continuously in both directions, supports natural interruptions (the
user starts talking, the agent stops), and runs tool calls concurrently
without blocking the conversation. It's built for voice assistants and
live, interactive experiences - not one-shot Q&A.

This file uses `ConsoleIO` (text in, text out) instead of audio, so you
can run it in any terminal without a microphone or speakers - useful for
understanding the event model before wiring up real audio in
`voice_agent.py` in this same lab.

Install:
    pip install "strands-agents[bidi]"

Run from the /labs root directory:
    python lab-17-bidirectional-streaming/text_bidi_agent.py
"""

import asyncio

from dotenv import load_dotenv
from strands_tools import calculator


class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    MAGENTA = '\033[95m'
    BOLD = '\033[1m'
    RESET = '\033[0m'


async def main() -> None:
    load_dotenv()

    print("=== Lab 17: Bidirectional Streaming (Text Demo) ===\n")
    print(f"{Colors.YELLOW}Note: bidirectional streaming requires the bidi extra (pip install 'strands-agents[bidi]') "
          f"and requires a realtime-capable model provider (Nova Sonic, OpenAI Realtime, "
          f"or Gemini Live) with credentials configured.{Colors.RESET}\n")

    from strands.bidi import BidiAgent
    from strands.bidi.io import ConsoleIO
    from strands.bidi.models import BedrockNovaSonicModel

    model = BedrockNovaSonicModel(model_id="amazon.nova-2-sonic-v1:0")
    agent = BidiAgent(
        model=model,
        system_prompt="You are a helpful voice assistant. Keep responses concise and natural.",
        tools=[calculator],
    )

    # Text-only I/O instead of AudioIO - useful for headless
    # environments, debugging, or environments without a microphone.
    text_io = ConsoleIO()

    print(f"{Colors.GREEN}✅ BidiAgent ready (text-only I/O). Type a message and press Enter.{Colors.RESET}")
    print(f"{Colors.CYAN}Try: 'What is 42 times 17?' or 'Tell me a fun fact about the ocean.'{Colors.RESET}")
    print("Press Ctrl+C to stop.\n")

    try:
        # agent.run() runs indefinitely (a persistent streaming session),
        # unlike the standard Agent's one-shot agent(prompt) call - it
        # only returns on KeyboardInterrupt or a connection-ending error.
        await agent.run(
            inputs=[text_io.input()],
            outputs=[text_io.output()],
        )
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}👋 Session ended.{Colors.RESET}")
    except Exception as e:
        print(f"\n{Colors.YELLOW}Session ended: {e}{Colors.RESET}")
        print(f"{Colors.YELLOW}💡 Make sure realtime model provider credentials "
              f"(e.g. AWS credentials for Nova Sonic) are configured.{Colors.RESET}")
        print(f"{Colors.YELLOW}💡 'Timed out waiting for audio bytes' is expected with Nova Sonic over "
              f"text-only I/O: it is a speech model. Run voice_agent.py for a real conversation.{Colors.RESET}")

    print("""
    💡 KEY TAKEAWAYS:
    - `Agent` is request-response: call it, get one answer back.
      `BidiAgent` is a persistent, continuously streaming connection - you
      call `agent.run(inputs=[...], outputs=[...])` once and it keeps
      the conversation open.
    - Swapping `ConsoleIO` for `AudioIO` is the only change needed to
      go from a text chat to a live voice conversation - the agent loop,
      tools, and hooks are identical either way.
    - Tool calls run CONCURRENTLY without blocking the stream - the model
      can keep talking (or listening) while a tool executes, unlike the
      standard `Agent`'s sequential, blocking tool execution.
    - Natural interruption handling (the user starts talking, the model
      stops) is built into the bidirectional loop - not something you
      implement yourself.

    Next: see voice_agent.py in this lab for the real audio version using
    your microphone and speakers.
    """)


if __name__ == "__main__":
    asyncio.run(main())
