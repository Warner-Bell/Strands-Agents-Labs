# Lab 12: Web UI for Strands Agents

## Overview

In this lab, you'll learn how to build web interfaces for your Strands agents using Streamlit. You'll create interactive chat applications that allow users to interact with AI agents through a browser-based interface.

**Duration**: 75 minutes

## Learning Objectives

By the end of this lab, you will be able to:
- Build a basic Streamlit chat interface for Strands agents
- Implement conversation history and session state
- Add streaming responses for better user experience
- Display tool usage information in the UI
- Customize the interface with sidebar controls

## Prerequisites

- Completed Labs 1-4 (basic agent creation and tools)
- Python 3.10+
- AWS credentials configured (for Bedrock)
- Basic understanding of web applications

## Files in This Lab

| File | Purpose |
|------|---------|
| `basic_chat.py` | Simple Streamlit chat interface with session state |
| `tools_chat.py` | Chat interface with tool usage display |
| `streaming_chat.py` | Streaming responses with callback handlers (sync, Streamlit-friendly) |
| `fastapi_streaming.py` | Async streaming via `agent.stream_async()` behind a FastAPI endpoint |
| `full_chat.py` | Full-featured app with sidebar controls |
| `challenge_web_ui.py` | Fill-in-the-blank exercise for Research Assistant UI |
| `challenge_web_ui_solution.py` | Complete solution for the challenge exercise |

### A Note on Two Streaming Styles

Strands supports two ways to consume streamed agent output:

- **`callback_handler`** (used in `streaming_chat.py`): a synchronous
  function the agent calls with each event. This is the right fit for
  Streamlit, which is itself synchronous.
- **`agent.stream_async()`** (used in `fastapi_streaming.py`): an async
  generator of event dicts, better suited to async frameworks like
  FastAPI, aiohttp, or Django Channels where you already have an event
  loop running.

Both surface the same underlying events (text chunks via `data`, tool
usage via `current_tool_use`, etc.) - pick whichever fits the framework
you're deploying behind.

## Setup

### Verify Installation

```bash
streamlit --version
```

---

## Part 1: Basic Chat Interface

### Understanding Streamlit

Streamlit is a Python framework that makes it easy to create web applications. Key concepts:

- **Session State**: Persists data across reruns (like conversation history)
- **Chat Elements**: Built-in components for chat interfaces
- **Widgets**: Interactive elements like buttons, sliders, text inputs

### Exercise 1.1: Your First Streamlit Agent App

Create a basic chat interface.

**First, open and review the file:** `lab-12-web-ui/basic_chat.py`

Study the Streamlit session state pattern and chat components.

**Run from the /labs root directory:**
```bash
streamlit run lab-12-web-ui/basic_chat.py --server.port 8080
```

Open `http://localhost:8080` in your browser.

**Key Code Concepts in `basic_chat.py`:**

```python
# Session state for conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask something..."):
    # Process and display
```

### Exercise 1.2: Understanding the Flow

1. User types a message in the chat input
2. Message is added to session state
3. Agent processes the message
4. Response is added to session state
5. Streamlit reruns and displays all messages

---

## Part 2: Adding Tools and Tool Display

### Exercise 2.1: Agent with Tools

Run the enhanced version with tool display.

**First, open and review the file:** `lab-12-web-ui/tools_chat.py`

Study how tool usage is displayed using st.info() and st.code().

**Run from the /labs root directory:**
```bash
streamlit run lab-12-web-ui/tools_chat.py --server.port 8080
```

This version shows:
- Tool usage information
- Tool inputs and outputs
- Better formatting for responses

### Exercise 2.2: Customizing Tool Display

The tool display uses Streamlit's `st.info()` and `st.code()` components:

```python
# Display tool usage
if "toolUse" in content_item:
    tool_use = content_item["toolUse"]
    st.info(f"🔧 Using tool: {tool_use.get('name')}")
    st.code(json.dumps(tool_use.get("input", {}), indent=2))
```

---

## Part 3: Streaming Responses

### Why Streaming?

Without streaming, users wait for the complete response before seeing anything. Streaming shows text as it's generated, providing a better user experience.

### Exercise 3.1: Implement Streaming

Run the streaming version.

**First, open and review the file:** `lab-12-web-ui/streaming_chat.py`

Study the callback handler pattern for streaming responses.

**Run from the /labs root directory:**
```bash
streamlit run lab-12-web-ui/streaming_chat.py --server.port 8080
```

**Key Streaming Concepts:**

```python
# Callback handler for streaming
def stream_callback(**kwargs):
    if "data" in kwargs:
        # Append text chunk to output
        st.session_state.current_response += kwargs["data"]
        # Update the display
        placeholder.markdown(st.session_state.current_response)

# Set callback on agent
agent.callback_handler = stream_callback
```

### Exercise 3.2 (extension): Async Streaming for Non-Streamlit Frameworks

Streamlit's synchronous model is why `streaming_chat.py` uses
`callback_handler`. If you're deploying behind an async web framework
instead (FastAPI, aiohttp, Django Channels), use `agent.stream_async()` -
an async generator over the same event types.

**First, open and review the file:** `lab-12-web-ui/fastapi_streaming.py`

**Run it:**
```bash
pip install fastapi uvicorn
uvicorn lab-12-web-ui.fastapi_streaming:app --reload --port 8000
```

**Test it in another terminal:**
```bash
curl -N -X POST http://localhost:8000/stream \
    -H "Content-Type: application/json" \
    -d '{"prompt": "What is 15 * 23? Then explain your answer briefly."}'
```

```python
# Async generator pattern (fastapi_streaming.py)
agent = Agent(tools=[calculator], callback_handler=None)

async for event in agent.stream_async(prompt):
    if "data" in event:
        yield event["data"]  # text chunk
```

---

## Part 4: Sidebar Controls

### Exercise 4.1: Adding Configuration Options

Run the full-featured version.

**First, open and review the file:** `lab-12-web-ui/full_chat.py`

Study the sidebar controls and how they affect agent configuration.

**Run from the /labs root directory:**
```bash
streamlit run lab-12-web-ui/full_chat.py --server.port 8080
```

This includes:
- Model selection in sidebar
- Temperature control
- Clear conversation button
- System prompt customization

### Sidebar Code Pattern

```python
with st.sidebar:
    st.title("⚙️ Settings")
    
    # Model selection
    model_choice = st.selectbox(
        "Model",
        ["Claude 3.5 Sonnet", "Claude 3 Haiku"]
    )
    
    # Temperature slider
    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.0,
        value=0.7
    )
    
    # Clear button
    if st.button("Clear Conversation"):
        st.session_state.messages = []
        st.rerun()
```

---

## Part 5: Production Considerations

### Session Management

For production apps, consider:
- User authentication (Cognito, Auth0)
- Persistent conversation storage (DynamoDB)
- Rate limiting

### Deployment Options

1. **Local Development**: `streamlit run app.py`
2. **Docker**: Containerize for consistent deployment
3. **AWS ECS/Fargate**: Scalable cloud deployment
4. **Streamlit Cloud**: Quick sharing for demos

### Example Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8080
CMD ["streamlit", "run", "app.py", "--server.port=8080", "--server.address=0.0.0.0"]
```

---

## Part 6: Learn to Build Your Own Streamlit Agent UI

Build a simple Streamlit web interface from scratch.

### Step-by-Step Build

**Create a new file:**
```bash
nano lab-12-web-ui/my_streamlit_app.py
```

**Type this minimal Streamlit agent:**
```python
import streamlit as st
from strands import Agent

st.title("My First Agent UI")

# Initialize agent
if "agent" not in st.session_state:
    st.session_state.agent = Agent()

# Initialize messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask something..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get agent response
    with st.chat_message("assistant"):
        response = st.session_state.agent(prompt)
        st.markdown(str(response))
        st.session_state.messages.append({"role": "assistant", "content": str(response)})
```

**Run from the /labs root directory:**
```bash
streamlit run lab-12-web-ui/my_streamlit_app.py --server.port 8080
```

**Open in browser:** `http://localhost:8080`

**What You Just Learned:**
- How to create a Streamlit chat interface
- How to manage session state
- How to display chat messages
- How to integrate Strands agents with Streamlit

---

## Challenge Exercise

Test your knowledge by completing the challenge file:

1. **Open the challenge file:** `labs/lab-12-web-ui/challenge_web_ui.py`
2. **Complete the TODO sections** to build a **Research Assistant** web interface that:
   - Has a sidebar with topic selection (Technology, Science, Business)
   - Uses the `http_request` tool to fetch information
   - Displays tool usage in an expandable section
   - Implements streaming responses
   - Allows clearing conversation history
3. **Save the file**
4. **Run from the /labs root directory:**
```bash
streamlit run lab-12-web-ui/challenge_web_ui.py --server.port 8080
```

### Success Criteria

- [ ] Sidebar displays with topic selection
- [ ] Agent responds to questions
- [ ] Tool usage is visible in expandable sections
- [ ] Streaming shows text progressively
- [ ] Clear button resets conversation

---

## Summary

In this lab, you learned:

1. **Basic Streamlit Chat**: Session state, chat components, message display
2. **Tool Integration**: Showing tool usage in the UI
3. **Streaming**: Real-time response display with callbacks
4. **Sidebar Controls**: Configuration options and settings
5. **Production**: Deployment considerations

## Next Steps

- Explore the official [Strands Agents samples](https://github.com/strands-agents/samples) for full-featured UI examples
- Add authentication with Amazon Cognito
- Deploy to AWS (see the deployment patterns in the [Strands Agents samples](https://github.com/strands-agents/samples))

## Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [Streamlit Chat Elements](https://docs.streamlit.io/library/api-reference/chat)
- [Strands Agents Samples](https://github.com/strands-agents/samples)

---

## Completion

🎉 **Congratulations! You have completed all 12 Strands Agents labs!**

You've mastered:
- ✅ Basic agent creation
- ✅ Specialized agents with system prompts
- ✅ Multiple model providers
- ✅ Custom tool development
- ✅ AWS service integration
- ✅ Multi-agent collaboration
- ✅ Observability and monitoring
- ✅ Production security
- ✅ Memory and persistence
- ✅ MCP server integration
- ✅ Guardrails and safety
- ✅ Web UI development

You're now ready to build production-grade AI agents with Strands!
