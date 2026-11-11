"""
Lab 12 Challenge: Research Assistant Web UI
===========================================
Build a complete web interface for a research assistant agent.

OBJECTIVE:
Create a Streamlit app that allows users to research topics
with an AI assistant that can fetch web content.

INSTRUCTIONS:
1. Replace all _____ with the correct code
2. Run with: streamlit run challenge_web_ui.py --server.port 8080
3. Test all features work correctly

FEATURES TO IMPLEMENT:
- Sidebar with topic selection
- Streaming responses
- Tool usage display
- Clear conversation button
"""

import streamlit as st
import json
from strands import Agent
from strands.models import BedrockModel
from strands_tools import http_request, current_time

# =============================================================================
# PAGE CONFIGURATION
# =============================================================================

# TODO 1: Configure the Streamlit page
# Hint: Use st.set_page_config with page_title, page_icon, and layout
# ANSWER FORMAT: page_title="Research Assistant", page_icon="🔍", layout="centered"
st.set_page_config(
    page_title="_____",      # Set a title like "Research Assistant"
    page_icon="_____",       # Use an emoji like "🔍"
    layout="_____"           # Use "centered" or "wide"
)

# =============================================================================
# TOPIC CONFIGURATIONS
# =============================================================================

# Research topic configurations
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

# =============================================================================
# SESSION STATE INITIALIZATION
# =============================================================================

# TODO 2: Initialize session state for messages
# Hint: Check if "messages" exists in st.session_state, if not create empty list
# ANSWER FORMAT: "messages" not in st.session_state: st.session_state.messages = []
if "_____" not in st.session_state:
    st.session_state._____ = []

# Initialize output buffer for streaming
if "output" not in st.session_state:
    st.session_state.output = []

# Initialize selected topic
if "selected_topic" not in st.session_state:
    st.session_state.selected_topic = "Technology"

# Initialize agent as None (will be created based on topic)
if "agent" not in st.session_state:
    st.session_state.agent = None

# =============================================================================
# SIDEBAR
# =============================================================================

with st.sidebar:
    st.title("🔍 Research Assistant")
    
    # TODO 3: Create a selectbox for topic selection
    # Hint: Use st.selectbox with options from TOPICS.keys()
    # ANSWER FORMAT: options=list(TOPICS.keys())
    topic = st.selectbox(
        "📚 Research Topic",
        options=list(_____.keys()),  # Get topic names
        index=list(TOPICS.keys()).index(st.session_state.selected_topic)
    )
    
    # Check if topic changed
    if topic != st.session_state.selected_topic:
        st.session_state.selected_topic = topic
        st.session_state.agent = None  # Reset agent for new topic
        st.session_state.messages = []  # Clear conversation
        st.rerun()
    
    st.divider()
    
    # Display suggested questions
    st.write("**💡 Try asking:**")
    for suggestion in TOPICS[topic]["suggestions"]:
        st.caption(f"• {suggestion}")
    
    st.divider()
    
    # TODO 4: Create a clear conversation button
    # Hint: Use st.button and reset messages, output, and agent
    # ANSWER FORMAT: messages = [], output = [], agent = None
    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state._____ = []      # Clear messages
        st.session_state._____ = []      # Clear output
        st.session_state._____ = None    # Reset agent
        st.rerun()
    
    st.divider()
    st.caption(f"Current topic: {st.session_state.selected_topic}")

# =============================================================================
# AGENT CREATION
# =============================================================================

# TODO 5: Create the agent if it doesn't exist
# Hint: Check if agent is None, then create with BedrockModel and Agent
# ANSWER FORMAT: if st.session_state.agent is None: ... system_prompt=TOPICS[...]["prompt"]
if st.session_state.agent is _____:
    # Create the model
    model = BedrockModel(
        model_id="global.anthropic.claude-sonnet-4-6",
        max_tokens=4096,
    )
    
    # Create the agent with topic-specific prompt
    st.session_state.agent = Agent(
        model=model,
        system_prompt=TOPICS[st.session_state.selected_topic]["_____"],  # Get the prompt
        tools=[http_request, current_time]
    )

# =============================================================================
# MAIN CHAT AREA
# =============================================================================

st.title(f"🔍 {st.session_state.selected_topic} Research")
st.caption("Ask questions and I'll help you research the topic!")

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if message.get("type") == "tool_use":
            with st.expander("🔧 Tool Used", expanded=False):
                st.code(message["content"])
        else:
            st.markdown(message["content"])

# =============================================================================
# CHAT INPUT AND RESPONSE
# =============================================================================

# TODO 6: Create the chat input
# Hint: Use st.chat_input with a placeholder message
# ANSWER FORMAT: st.chat_input("Ask a research question...")
if prompt := st.chat_input("_____"):  # Add placeholder like "Ask a research question..."
    
    # Add user message to history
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
    
    # TODO 7: Create the streaming callback handler
    # ANSWER FORMAT: add_to_output("text", kwargs["data"])
    def stream_callback(**kwargs):
        """Handle streaming events from the agent."""
        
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
        
        # Handle text data
        # HINT: Text data type is "text"
        if "data" in kwargs:
            add_to_output("_____", kwargs["data"])  # What type is text data?
        
        # Handle tool usage
        elif "current_tool_use" in kwargs and kwargs["current_tool_use"].get("name"):
            tool = kwargs["current_tool_use"]
            tool_text = f"Using: {tool['name']}\nInput: {json.dumps(tool.get('input', {}), indent=2)}"
            add_to_output("tool_use", tool_text, append=False)
        
        # Update display
        with placeholder.container():
            for item in st.session_state.output:
                if item["type"] == "text":
                    st.markdown(item["content"])
                elif item["type"] == "tool_use":
                    with st.expander("🔧 Fetching information...", expanded=True):
                        st.code(item["content"])
    
    # TODO 8: Set the callback handler and call the agent
    # Hint: Set agent.callback_handler = stream_callback, then call agent(prompt)
    # ANSWER FORMAT: callback_handler = stream_callback, agent(prompt)
    st.session_state.agent._____ = stream_callback
    response = st.session_state._____(prompt)
    
    # Save messages to history
    for item in st.session_state.output:
        st.session_state.messages.append({
            "role": "assistant",
            "type": item["type"],
            "content": item["content"]
        })

# =============================================================================
# SUCCESS CRITERIA
# =============================================================================
"""
When complete, your app should:
✅ Display a sidebar with topic selection (Technology, Science, Business)
✅ Show suggested questions for each topic
✅ Have a working clear conversation button
✅ Stream responses in real-time
✅ Show tool usage in expandable sections
✅ Maintain conversation history
"""
