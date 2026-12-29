import os
import streamlit as st

# Load Groq API key from Streamlit Secrets
try:
    os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]
except (KeyError, FileNotFoundError):
    pass

from app.services.chatbot import ChatBot

st.set_page_config(
    page_title="Chat Bot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Chat Bot")
st.caption("Powered by Groq")

if "chatbot" not in st.session_state:
    st.session_state.chatbot = ChatBot()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask me anything..."):
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = st.session_state.chatbot.bot(prompt)
                st.markdown(response)

                st.session_state.messages.append(
                    {"role": "assistant", "content": response}
                )
            except Exception:
                st.error("Something went wrong. Please try again.")
