# Lab 17: Bidirectional Streaming / Voice Agents

## Overview

This is a **new lab added in the 2026 update**, covering an entirely new
capability area not present in any prior version of this platform:
real-time, bidirectional (voice/text) streaming conversations via
`BidiAgent` - a streaming agent (in `strands.bidi` since SDK 1.58) distinct from the standard
`Agent` used everywhere else in this course.

**Duration**: 60 minutes

## Learning Objectives

- Understand the architectural difference between `Agent`
  (request-response) and `BidiAgent` (persistent, continuously streaming)
- Run a text-only bidirectional agent to see the event model without
  audio hardware
- Run a real voice agent using your microphone and speakers
- Understand concurrent tool execution and natural interruption handling
  in the bidirectional loop

## Prerequisites

- Completed Lab 4 (tools) and Lab 3 (model providers)
- Python 3.10+ (3.12+ required specifically for Nova Sonic)
- For the voice demo: a working microphone and speakers, plus PortAudio
  installed at the OS level
- AWS credentials with Bedrock Nova Sonic model access enabled (or OpenAI
  Realtime / Gemini Live credentials - see Alternative Providers below)

## Technical Breakdown

### Agent vs. BidiAgent

| | `Agent` | `BidiAgent` |
|---|---------|-------------|
| Pattern | Request-response | Persistent, continuous streaming |
| Interaction | `agent(prompt)` → one result | `await agent.run(inputs=[...], outputs=[...])` → runs until stopped |
| Tool execution | Sequential, blocks the response | Concurrent, non-blocking |
| Interruptions | N/A | Built-in (user talks over the agent, it stops) |
| Best for | Chatbots, CLI tools, API endpoints | Voice assistants, live transcription, interactive multi-modal apps |

### Installing Bidirectional Streaming Support

```bash
# All providers + local mic/speaker I/O
pip install "strands-agents[bidi-all,bidi-pyaudio]"

# Just Nova Sonic, no local audio I/O (e.g. text-only or server-side)
pip install "strands-agents[bidi]"
```

Platform audio prerequisites:
- **macOS**: `brew install portaudio`
- **Linux (Ubuntu/Debian)**: `sudo apt-get install portaudio19-dev`
- **Windows**: the PyAudio wheel bundles PortAudio

### Minimal Voice Agent

```python
import asyncio
from strands.bidi import BidiAgent
from strands.bidi.io import AudioIO
from strands.bidi.models import BedrockNovaSonicModel

model = BedrockNovaSonicModel(model_id="amazon.nova-2-sonic-v1:0")
agent = BidiAgent(model=model, system_prompt="You are a helpful voice assistant.")
audio_io = AudioIO()

async def main():
    await agent.run(inputs=[audio_io.input()], outputs=[audio_io.output()])

asyncio.run(main())
```

Swap `AudioIO` for `ConsoleIO` (both from `strands.bidi.io`)
to get the exact same agent behavior over plain text instead of audio -
useful for debugging, headless environments, or before you've wired up
real audio hardware.

> **Nova Sonic caveat (observed on SDK 1.58).** Nova Sonic is a speech model. With
> `ConsoleIO` alone it connects and accepts your typed turn, then closes the session
> after about 55 seconds with "Timed out waiting for audio bytes or interactive
> content" because no audio stream is flowing. Use `text_bidi_agent.py` to learn the
> wiring and event model, then run `voice_agent.py` (which pairs `AudioIO` with
> `ConsoleIO` for a live transcript) for an actual conversation. OpenAI Realtime and
> Gemini Live accept text turns per their docs, but that path is not verified here.

### Files in This Lab

| File | Purpose |
|------|---------|
| `text_bidi_agent.py` | `BidiAgent` + `ConsoleIO` - the event model, no audio hardware required |
| `voice_agent.py` | Full voice assistant with `AudioIO` (mic + speakers) plus a live text transcript |

## Step-by-Step Walkthrough

### Step 1: Run the Text-Only Demo

**First, open and review:** `lab-17-bidirectional-streaming/text_bidi_agent.py`

```bash
pip install "strands-agents[bidi]"
python lab-17-bidirectional-streaming/text_bidi_agent.py
```

Type messages and watch the agent respond - the same underlying
`BidiAgent` loop as the voice demo, just without audio I/O.

### Step 2: Run the Voice Agent

```bash
pip install "strands-agents[bidi,bidi-pyaudio]"
python lab-17-bidirectional-streaming/voice_agent.py
```

**Try:**
- Ask "What time is it?" or "What's 17 times 23?" out loud
- Interrupt the agent mid-sentence by talking over it - it should stop
  and listen instead of finishing its sentence

## Alternative Model Providers

Bidirectional streaming isn't limited to Amazon Nova Sonic:

```python
from strands.bidi.models.openai import OpenAIRealtimeModel   # OpenAI Realtime API
from strands.bidi.models.google import GoogleGeminiLiveModel  # Google Gemini Live
```

Each has its own credential requirements (`OPENAI_API_KEY`,
`GEMINI_API_KEY`, respectively) but plugs into the same `BidiAgent` and
I/O classes shown above.

## Expected Outcomes

- Explain when to reach for `BidiAgent` instead of `Agent`
- Run a text-based bidirectional conversation
- Run a real voice assistant with microphone/speaker I/O
- Understand concurrent tool execution and interruption handling unique
  to the bidirectional loop

## Completion

🎉 You've completed Lab 17! **Next:** Continue to
[Lab 18: Strands Evals SDK In Depth](../lab-18-strands-evals-deep-dive/README.md)
for a deeper look at agent evaluation, including red-teaming and chaos
testing.
