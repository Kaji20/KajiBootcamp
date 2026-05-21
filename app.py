"""Streamlit web UI for the Kaji Agent."""

import uuid

import streamlit as st

from agent.config import OPENAI_API_KEY

st.set_page_config(page_title="Kaji Agent", page_icon="🤖", layout="centered")

st.title("🤖 Kaji Agent")
st.caption("A conversational AI chatbot with persistent memory")

# --- Sidebar ---
with st.sidebar:
    st.header("Settings")

    api_key = st.text_input(
        "OpenAI API Key",
        value=OPENAI_API_KEY,
        type="password",
        help="Enter your OpenAI API key. It can also be set via the OPENAI_API_KEY env var.",
    )

    if "thread_id" not in st.session_state:
        st.session_state.thread_id = uuid.uuid4().hex[:8]

    thread_id = st.text_input("Thread ID", value=st.session_state.thread_id)
    st.session_state.thread_id = thread_id

    if st.button("🔄 New Conversation"):
        st.session_state.thread_id = uuid.uuid4().hex[:8]
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.markdown(
        "**How it works:**\n"
        "- Each thread maintains its own conversation history\n"
        "- Memory persists across sessions via SQLite\n"
        "- The agent can use tools (calculator, date/time)\n"
        "- Reuse a thread ID to continue a past conversation"
    )

# --- Validate API key ---
if not api_key:
    st.warning("Please enter your OpenAI API key in the sidebar to get started.")
    st.stop()

# Patch the key into config if provided via UI
import agent.config as agent_config  # noqa: E402

agent_config.OPENAI_API_KEY = api_key

from agent.graph import create_agent  # noqa: E402

# --- Chat history ---
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# --- Chat input ---
if prompt := st.chat_input("Ask me anything..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                agent, config = create_agent(st.session_state.thread_id)
                result = agent.invoke(
                    {"messages": [{"role": "user", "content": prompt}]},
                    config=config,
                )
                response = result["messages"][-1].content
                st.markdown(response)
                st.session_state.messages.append({"role": "assistant", "content": response})
            except Exception as e:
                st.error(f"Error: {e}")
