"""
Lab 12: Basic Chat Interface
============================
A simple Streamlit chat interface for a Strands agent.

Run with: streamlit run basic_chat.py --server.port 8080
"""

import streamlit as st
from strands import Agent
from strands.models import BedrockModel

# Page configuration
st.set_page_config(
    page_title="Strands Chat",
    page_icon="🤖",
    layout="centered"
)

# Title
st.title("🤖 Strands Agent Chat")
st.write("A simple chat interface for your AI assistant.")

# Initialize session state for conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Initialize the agent (only once per session)
if "agent" not in st.session_state:
    # Configure the model
    model = BedrockModel(
        model_id="global.anthropic.claude-sonnet-4-6",
        max_tokens=4096,
    )
    
    # Create the agent
    st.session_state.agent = Agent(
        model=model,
        system_prompt="""You are a helpful AI assistant. 
        Be concise and friendly in your responses.
        Use markdown formatting when appropriate."""
    )

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Type your message..."):
    # Add user message to history
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get agent response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            # Call the agent
            response = st.session_state.agent(prompt)
            
            # Extract text from response
            assistant_response = str(response)
            
            # Display response
            st.markdown(assistant_response)
    
    # Add assistant response to history
    st.session_state.messages.append({
        "role": "assistant",
        "content": assistant_response
    })

# Sidebar with info
with st.sidebar:
    st.title("ℹ️ About")
    st.write("""
    This is a basic Strands agent chat interface.
    
    **Features:**
    - Conversation history
    - Session persistence
    - Simple UI
    
    **Model:** Claude 3.5 Sonnet
    """)
    
    # Clear conversation button
    if st.button("🗑️ Clear Conversation"):
        st.session_state.messages = []
        # Reset agent conversation
        if "agent" in st.session_state:
            st.session_state.agent = Agent(
                model=BedrockModel(
                    model_id="global.anthropic.claude-sonnet-4-6",
                    max_tokens=4096,
                ),
                system_prompt="""You are a helpful AI assistant. 
                Be concise and friendly in your responses.
                Use markdown formatting when appropriate."""
            )
        st.rerun()
