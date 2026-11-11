"""
╔══════════════════════════════════════════════════════════════════════════════╗
║            LAB 12 CHALLENGE SOLUTION: Research Assistant Web UI              ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  This is the completed solution for reference.                               ║
║  Try to complete challenge_web_ui.py on your own first!                      ║
║                                                                              ║
║  Run with: streamlit run challenge_web_ui_solution.py --server.port 8080     ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import streamlit as st
import json
from strands import Agent
from strands.models import BedrockModel
from strands_tools import http_request, current_time

# Page Configuration
st.set_page_config(
    page_title="Research Assistant",
    page_icon="🔍",
    layout="centered"
)

# Topic Configurations
TOPICS = {
    "Technology": {
        "prompt": """You are a technology research assistant.
            Help users understand tech topics, trends, and news.
            Use http_request to fetch current information when needed.""",
        "suggestions": [
            "What are the latest AI developments?",
            "Explain cloud computing basics",
            "What is quantum computing?"
        ]
    },
    "Science": {
        "prompt": """You are a science research assistant.
            Help users understand scientific concepts and discoveries.
            Use http_request to fetch current research when needed.""",
        "suggestions": [
            "Explain how vaccines work",
            "What causes climate change?",
            "How do black holes form?"
        ]
    },
    "Business": {
        "prompt": """You are a business research assistant.
            Help users understand business concepts and market trends.
            Use http_request to fetch current business news when needed.""",
        "suggestions": [
            "What is market capitalization?",
            "Explain supply chain management",
            "How do startups get funding?"
        ]
    }
}

# Session State Initialization
if "messages" not in st.session_state:
    st.session_state.messages = []

if "output" not in st.session_state:
    st.session_state.output = []

if "selected_topic" not in st.session_state:
    st.session_state.selected_topic = "Technology"

if "agent" not in st.session_state:
    st.session_state.agent = None

# Sidebar
with st.sidebar:
    st.title("🔍 Research Assistant")
    
    topic = st.selectbox(
        "📚 Research Topic",
        options=list(TOPICS.keys()),
        index=list(TOPICS.keys()).index(st.session_state.selected_topic)
    )
    
    if topic != st.session_state.selected_topic:
        st.session_state.selected_topic = topic
        st.session_state.agent = None
        st.session_state.messages = []
        st.rerun()
    
    st.divider()
    
    st.write("**💡 Try asking:**")
    for suggestion in TOPICS[topic]["suggestions"]:
        st.caption(f"• {suggestion}")
    
    st.divider()
    
    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.output = []
        st.session_state.agent = None
        st.rerun()
    
    st.divider()
    st.caption(f"Current topic: {st.session_state.selected_topic}")

# Agent Creation
if st.session_state.agent is None:
    model = BedrockModel(
        model_id="global.anthropic.claude-sonnet-4-6",
        max_tokens=4096,
    )
    
    st.session_state.agent = Agent(
        model=model,
        system_prompt=TOPICS[st.session_state.selected_topic]["prompt"],
        tools=[http_request, current_time]
    )

# Main Chat Area
st.title(f"🔍 {st.session_state.selected_topic} Research")
st.caption("Ask questions and I'll help you research the topic!")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if message.get("type") == "tool_use":
            with st.expander("🔧 Tool Used", expanded=False):
                st.code(message["content"])
        else:
            st.markdown(message["content"])

# Chat Input and Response
if prompt := st.chat_input("Ask a research question..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    with st.chat_message("user"):
        st.markdown(prompt)
    
    with st.chat_message("assistant"):
        placeholder = st.empty()
    
    st.session_state.output = []
    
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
                elif item["type"] == "tool_use":
                    with st.expander("🔧 Fetching information...", expanded=True):
                        st.code(item["content"])
    
    st.session_state.agent.callback_handler = stream_callback
    response = st.session_state.agent(prompt)
    
    for item in st.session_state.output:
        st.session_state.messages.append({
            "role": "assistant",
            "type": item["type"],
            "content": item["content"]
        })
