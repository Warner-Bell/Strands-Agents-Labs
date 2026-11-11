"""
Lab 12: Chat Interface with Tool Display
=========================================
A Streamlit chat that shows tool usage information.

Run with: streamlit run tools_chat.py --server.port 8080
"""

import streamlit as st
import json
from strands import Agent
from strands.models import BedrockModel
from strands_tools import calculator, current_time, http_request

# Page configuration
st.set_page_config(
    page_title="Strands Tools Chat",
    page_icon="🛠️",
    layout="centered"
)

# Title
st.title("🛠️ Strands Agent with Tools")
st.write("Chat with an agent that can use tools. Watch the tool usage in real-time!")

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "start_index" not in st.session_state:
    st.session_state.start_index = 0

# Initialize the agent with tools
if "agent" not in st.session_state:
    model = BedrockModel(
        model_id="global.anthropic.claude-sonnet-4-6",
        max_tokens=4096,
    )
    
    st.session_state.agent = Agent(
        model=model,
        system_prompt="""You are a helpful assistant with access to tools.
        
        You can:
        - Perform calculations using the calculator
        - Check the current time
        - Make HTTP requests to fetch web content
        
        Always explain what tools you're using and why.""",
        tools=[calculator, current_time, http_request]
    )

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask something (try: 'What time is it?' or 'Calculate 15% of 250')"):
    # Add user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get agent response
    with st.chat_message("assistant"):
        with st.spinner("Processing..."):
            response = st.session_state.agent(prompt)
        
        # Extract and display the response with tool information
        assistant_response = ""
        start_index = st.session_state.start_index
        
        # Process agent messages to show tool usage
        for m in st.session_state.agent.messages[start_index:]:
            if m.get("role") == "assistant":
                for content_item in m.get("content", []):
                    # Text response
                    if "text" in content_item:
                        assistant_response = content_item["text"]
                        st.markdown(content_item["text"])
                    
                    # Tool usage
                    elif "toolUse" in content_item:
                        tool_use = content_item["toolUse"]
                        tool_name = tool_use.get("name", "unknown")
                        tool_input = tool_use.get("input", {})
                        
                        with st.expander(f"🔧 Tool: {tool_name}", expanded=False):
                            st.write("**Input:**")
                            st.code(json.dumps(tool_input, indent=2), language="json")
            
            # Tool results
            elif m.get("role") == "user":
                for content_item in m.get("content", []):
                    if "toolResult" in content_item:
                        tool_result = content_item["toolResult"]
                        status = tool_result.get("status", "unknown")
                        
                        with st.expander(f"📤 Tool Result ({status})", expanded=False):
                            for result_content in tool_result.get("content", []):
                                if "text" in result_content:
                                    st.code(result_content["text"][:500])  # Limit display
        
        # Update start index for next interaction
        st.session_state.start_index = len(st.session_state.agent.messages)
    
    # Add to history
    st.session_state.messages.append({
        "role": "assistant",
        "content": assistant_response
    })

# Sidebar
with st.sidebar:
    st.title("🛠️ Available Tools")
    
    st.write("**calculator**")
    st.caption("Perform mathematical calculations")
    
    st.write("**current_time**")
    st.caption("Get the current date and time")
    
    st.write("**http_request**")
    st.caption("Fetch content from URLs")
    
    st.divider()
    
    st.write("**Try these prompts:**")
    st.code("What's 25% of 180?")
    st.code("What time is it?")
    st.code("What's the square root of 144?")
    
    st.divider()
    
    if st.button("🗑️ Clear Conversation"):
        st.session_state.messages = []
        st.session_state.start_index = 0
        st.session_state.agent = Agent(
            model=BedrockModel(
                model_id="global.anthropic.claude-sonnet-4-6",
                max_tokens=4096,
            ),
            system_prompt="""You are a helpful assistant with access to tools.
            You can perform calculations, check time, and make HTTP requests.
            Always explain what tools you're using and why.""",
            tools=[calculator, current_time, http_request]
        )
        st.rerun()
