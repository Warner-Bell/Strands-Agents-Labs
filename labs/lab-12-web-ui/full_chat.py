"""
Lab 12: Full-Featured Chat Interface
====================================
A complete Streamlit chat with all features combined.

Run with: streamlit run full_chat.py --server.port 8080
"""

import streamlit as st
import json
from strands import Agent
from strands.models import BedrockModel
from strands_tools import calculator, current_time, http_request

# Page configuration
st.set_page_config(
    page_title="Strands Assistant",
    page_icon="🚀",
    layout="wide"
)

# Model configurations
MODELS = {
    "Claude Sonnet 4.6": "global.anthropic.claude-sonnet-4-6",
    "Claude Haiku 4.5": "us.anthropic.claude-haiku-4-5-20251001-v1:0",
}

# System prompt templates
SYSTEM_PROMPTS = {
    "General Assistant": """You are a helpful AI assistant.
        Be concise, friendly, and use markdown formatting.
        You have access to tools for calculations, time, and web requests.""",
    
    "Code Helper": """You are a coding assistant specializing in Python.
        Help with code questions, debugging, and best practices.
        Format code examples properly with syntax highlighting.""",
    
    "Research Assistant": """You are a research assistant.
        Help find information, summarize content, and answer questions.
        Use the http_request tool to fetch relevant information when needed.
        Always cite your sources.""",
}

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "output" not in st.session_state:
    st.session_state.output = []

if "agent" not in st.session_state:
    st.session_state.agent = None

if "current_model" not in st.session_state:
    st.session_state.current_model = "Claude Sonnet 4.6"

if "current_prompt" not in st.session_state:
    st.session_state.current_prompt = "General Assistant"

# Sidebar configuration
with st.sidebar:
    st.title("⚙️ Settings")
    
    # Model selection
    selected_model = st.selectbox(
        "🤖 Model",
        options=list(MODELS.keys()),
        index=list(MODELS.keys()).index(st.session_state.current_model)
    )
    
    # System prompt selection
    selected_prompt = st.selectbox(
        "📝 Assistant Type",
        options=list(SYSTEM_PROMPTS.keys()),
        index=list(SYSTEM_PROMPTS.keys()).index(st.session_state.current_prompt)
    )
    
    # Temperature slider
    temperature = st.slider(
        "🌡️ Temperature",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1,
        help="Higher = more creative, Lower = more focused"
    )
    
    # Max tokens
    max_tokens = st.slider(
        "📊 Max Tokens",
        min_value=256,
        max_value=4096,
        value=2048,
        step=256
    )
    
    st.divider()
    
    # Streaming toggle
    use_streaming = st.checkbox("⚡ Enable Streaming", value=True)
    
    # Show tool usage toggle
    show_tools = st.checkbox("🔧 Show Tool Usage", value=True)
    
    st.divider()
    
    # Apply settings button
    if st.button("✅ Apply Settings", use_container_width=True):
        st.session_state.current_model = selected_model
        st.session_state.current_prompt = selected_prompt
        st.session_state.agent = None  # Force recreation
        st.rerun()
    
    # Clear conversation button
    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.output = []
        st.session_state.agent = None
        st.rerun()
    
    st.divider()
    
    # Info section
    st.caption("**Current Settings:**")
    st.caption(f"Model: {st.session_state.current_model}")
    st.caption(f"Type: {st.session_state.current_prompt}")

# Create/recreate agent if needed
if st.session_state.agent is None:
    model = BedrockModel(
        model_id=MODELS[st.session_state.current_model],
        max_tokens=max_tokens,
        temperature=temperature,
    )
    
    st.session_state.agent = Agent(
        model=model,
        system_prompt=SYSTEM_PROMPTS[st.session_state.current_prompt],
        tools=[calculator, current_time, http_request]
    )

# Main chat area
st.title("🚀 Strands Assistant")
st.caption(f"Using {st.session_state.current_model} as {st.session_state.current_prompt}")

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if message.get("type") == "tool_use" and show_tools:
            with st.expander("🔧 Tool Usage", expanded=False):
                st.code(message["content"])
        elif message.get("type") != "tool_use":
            st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Type your message..."):
    # Add user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Prepare response area
    with st.chat_message("assistant"):
        placeholder = st.empty()
    
    # Reset output buffer
    st.session_state.output = []
    
    if use_streaming:
        # Streaming callback
        def stream_callback(**kwargs):
            def add_to_output(output_type, content, append=True):
                if len(st.session_state.output) == 0:
                    st.session_state.output.append({"type": output_type, "content": content})
                else:
                    last = st.session_state.output[-1]
                    if last["type"] == output_type and append:
                        st.session_state.output[-1]["content"] += content
                    elif last["type"] != output_type:
                        st.session_state.output.append({"type": output_type, "content": content})
                    else:
                        st.session_state.output[-1]["content"] = content
            
            if "data" in kwargs:
                add_to_output("text", kwargs["data"])
            elif "current_tool_use" in kwargs and kwargs["current_tool_use"].get("name"):
                tool = kwargs["current_tool_use"]
                tool_text = f"Using: {tool['name']}\nInput: {json.dumps(tool.get('input', {}), indent=2)}"
                add_to_output("tool_use", tool_text, append=False)
            
            with placeholder.container():
                for item in st.session_state.output:
                    if item["type"] == "text":
                        st.markdown(item["content"])
                    elif item["type"] == "tool_use" and show_tools:
                        with st.expander("🔧 Tool Usage", expanded=True):
                            st.code(item["content"])
        
        st.session_state.agent.callback_handler = stream_callback
        response = st.session_state.agent(prompt)
        
        # Save to history
        for item in st.session_state.output:
            st.session_state.messages.append({
                "role": "assistant",
                "type": item["type"],
                "content": item["content"]
            })
    
    else:
        # Non-streaming response
        with st.spinner("Thinking..."):
            response = st.session_state.agent(prompt)
        
        assistant_response = str(response)
        placeholder.markdown(assistant_response)
        
        st.session_state.messages.append({
            "role": "assistant",
            "content": assistant_response
        })
