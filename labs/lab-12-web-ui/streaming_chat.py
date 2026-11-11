"""
Lab 12: Streaming Chat Interface
================================
A Streamlit chat with real-time streaming responses.

Run with: streamlit run streaming_chat.py --server.port 8080
"""

import streamlit as st
from strands import Agent
from strands.models import BedrockModel
from strands_tools import calculator, current_time

# Page configuration
st.set_page_config(
    page_title="Streaming Chat",
    page_icon="⚡",
    layout="centered"
)

# Title
st.title("⚡ Streaming Strands Chat")
st.write("Watch responses appear in real-time as the agent thinks!")

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "output" not in st.session_state:
    st.session_state.output = []

# Initialize the agent
if "agent" not in st.session_state:
    model = BedrockModel(
        model_id="global.anthropic.claude-sonnet-4-6",
        max_tokens=4096,
    )
    
    st.session_state.agent = Agent(
        model=model,
        system_prompt="""You are a helpful AI assistant.
        Provide detailed, well-formatted responses.
        Use markdown for better readability.""",
        tools=[calculator, current_time]
    )

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if message.get("type") == "tool_use":
            st.code(message["content"])
        else:
            st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask something..."):
    # Add user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Prepare for streaming response
    with st.chat_message("assistant"):
        placeholder = st.empty()
    
    # Reset output buffer
    st.session_state.output = []
    
    # Streaming callback handler
    def stream_callback(**kwargs):
        """Handle streaming events from the agent."""
        
        def add_to_output(output_type, content, append=True):
            """Add content to the output buffer."""
            if len(st.session_state.output) == 0:
                st.session_state.output.append({
                    "type": output_type,
                    "content": content
                })
            else:
                last_item = st.session_state.output[-1]
                if last_item["type"] == output_type and append:
                    st.session_state.output[-1]["content"] += content
                elif last_item["type"] != output_type:
                    st.session_state.output.append({
                        "type": output_type,
                        "content": content
                    })
                else:
                    st.session_state.output[-1]["content"] = content
        
        # Process different event types
        if "data" in kwargs:
            # Text chunk from the model
            add_to_output("text", kwargs["data"])
        
        elif "current_tool_use" in kwargs and kwargs["current_tool_use"].get("name"):
            # Tool is being used
            tool_info = kwargs["current_tool_use"]
            tool_text = f"🔧 Using: {tool_info['name']} with {tool_info.get('input', {})}"
            add_to_output("tool_use", tool_text, append=False)
        
        # Update the display
        with placeholder.container():
            for item in st.session_state.output:
                if item["type"] == "text":
                    st.markdown(item["content"])
                elif item["type"] == "tool_use":
                    st.info(item["content"])
    
    # Set the callback handler
    st.session_state.agent.callback_handler = stream_callback
    
    # Get response (streaming happens via callback)
    response = st.session_state.agent(prompt)
    
    # Save messages to history
    for item in st.session_state.output:
        st.session_state.messages.append({
            "role": "assistant",
            "type": item["type"],
            "content": item["content"]
        })

# Sidebar
with st.sidebar:
    st.title("⚡ Streaming Info")
    
    st.write("""
    **How Streaming Works:**
    
    1. Agent starts generating response
    2. Callback receives text chunks
    3. UI updates in real-time
    4. User sees text as it's created
    
    **Benefits:**
    - Better user experience
    - Faster perceived response
    - Can see tool usage live
    """)
    
    st.divider()
    
    st.write("**Try asking:**")
    st.code("Explain how AI works")
    st.code("What's 15 * 23?")
    st.code("Write a haiku about coding")
    
    st.divider()
    
    if st.button("🗑️ Clear Conversation"):
        st.session_state.messages = []
        st.session_state.output = []
        st.session_state.agent = Agent(
            model=BedrockModel(
                model_id="global.anthropic.claude-sonnet-4-6",
                max_tokens=4096,
            ),
            system_prompt="""You are a helpful AI assistant.
            Provide detailed, well-formatted responses.
            Use markdown for better readability.""",
            tools=[calculator, current_time]
        )
        st.rerun()
