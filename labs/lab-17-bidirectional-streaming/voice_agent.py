#!/usr/bin/env python3
"""
Lab 17: Bidirectional Streaming - Voice Agent
==================================================
The real thing: a voice assistant using your microphone and speakers,
built on `BidiAgent` + `AudioIO`. This is the same architecture shown
in `text_bidi_agent.py`, with audio I/O swapped in for text I/O - nothing
else about the agent, tools, or loop changes.

Requirements:
    pip install "strands-agents[bidi,bidi-pyaudio]"
    # macOS:            brew install portaudio
    # Ubuntu/Debian:    sudo apt-get install portaudio19-dev
    # Windows:           PyAudio wheel bundles PortAudio automatically

Model access: Nova Sonic requires Python 3.12+ and Bedrock model access
enabled in the console; export AWS credentials as usual.

Run from the /labs root directory:
    python lab-17-bidirectional-streaming/voice_agent.py

Speak into your microphone, and interrupt the agent mid-response by
talking over it - the SDK handles that automatically. Press Ctrl+C to stop.
"""

import asyncio

from dotenv import load_dotenv
from strands_tools import calculator, current_time


class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    MAGENTA = '\033[95m'
    BOLD = '\033[1m'
    RESET = '\033[0m'


async def main() -> None:
    load_dotenv()

    print("=== Lab 17: Bidirectional Streaming - Voice Agent ===\n")

    from strands.bidi import BidiAgent
    from strands.bidi.io import AudioIO, ConsoleIO
    from strands.bidi.models import BedrockNovaSonicModel

    model = BedrockNovaSonicModel(model_id="amazon.nova-2-sonic-v1:0")
    agent = BidiAgent(
        model=model,
        system_prompt="""
        You are a helpful voice assistant. Keep responses concise and
        natural, since they'll be spoken aloud. Use tools when the user
        asks for a calculation or the current time.
        """,
        tools=[calculator, current_time],
    )

    audio_io = AudioIO()
    # Also attach text output so a transcript prints to the console
    # alongside the spoken audio - handy for following along or debugging.
    text_io = ConsoleIO()

    print(f"{Colors.GREEN}✅ Voice agent ready. Speak into your microphone.{Colors.RESET}")
    print(f"{Colors.CYAN}Try asking: 'What time is it?' or 'What's 17 times 23?'{Colors.RESET}")
    print(f"{Colors.YELLOW}You can interrupt the agent mid-response just by talking - "
          f"it will stop and listen.{Colors.RESET}")
    print("Press Ctrl+C to stop.\n")

    try:
        # agent.run() runs indefinitely (a persistent streaming session)
        # until Ctrl+C or a connection-ending error - unlike the standard
        # Agent's one-shot agent(prompt) call.
        await agent.run(
            inputs=[audio_io.input()],
            outputs=[audio_io.output(), text_io.output()],  # audio + transcript
        )
    except Exception as e:
        print(f"\n{Colors.YELLOW}Session ended: {e}{Colors.RESET}")
        print(f"{Colors.YELLOW}💡 Make sure AWS credentials are configured and Nova Sonic "
              f"model access is enabled in the Bedrock console.{Colors.RESET}")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}👋 Voice session ended.{Colors.RESET}")
