#!/usr/bin/env python3
"""
Lab 12 (extension): Async Streaming with FastAPI
====================================================
`streaming_chat.py` in this lab streams responses to Streamlit using the
synchronous `callback_handler` pattern - still fully supported, but the SDK
now also offers `agent.stream_async()`, an async generator of structured
event dicts that's a better fit for async web frameworks like FastAPI,
aiohttp, or Django Channels (Streamlit itself is synchronous, which is why
that file uses callback_handler instead).

This file shows the modern async pattern via a minimal FastAPI streaming
endpoint. It's not a Streamlit app - run it directly and hit it with curl
or any HTTP client that can read a streamed response.

Run from the /labs root directory:
    pip install fastapi uvicorn
    uvicorn lab-12-web-ui.fastapi_streaming:app --reload --port 8000

Then, in another terminal:
    curl -N -X POST http://localhost:8000/stream \\
        -H "Content-Type: application/json" \\
        -d '{"prompt": "What is 15 * 23? Then explain your answer briefly."}'
"""

from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from strands import Agent
from strands_tools import calculator

app = FastAPI(title="Strands Streaming Demo")


class PromptRequest(BaseModel):
    prompt: str


@app.post("/stream")
async def stream_response(request: PromptRequest):
    async def generate():
        # callback_handler=None disables the synchronous streaming path
        # entirely - stream_async() below is the sole consumer of events.
        agent = Agent(tools=[calculator], callback_handler=None)
        try:
            async for event in agent.stream_async(request.prompt):
                if "data" in event:
                    # `data` chunks are the model's text output as it's
                    # generated - stream only those to the HTTP client.
                    yield event["data"]
                elif "current_tool_use" in event and event["current_tool_use"].get("name"):
                    tool_name = event["current_tool_use"]["name"]
                    yield f"\n[tool: {tool_name}]\n"
        except Exception as e:
            yield f"\n[error: {e}]\n"

    return StreamingResponse(generate(), media_type="text/plain")


@app.get("/")
async def root():
    return {
        "message": "POST to /stream with {'prompt': '...'} to get a streamed response.",
        "example": "curl -N -X POST http://localhost:8000/stream -H 'Content-Type: application/json' -d '{\"prompt\": \"hello\"}'",
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
