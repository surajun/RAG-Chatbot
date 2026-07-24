import streamlit as st
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage

# -----------------------
# Page Configuration
# -----------------------
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 AI Chatbot")

# -----------------------
# Load Model
# -----------------------
llm = ChatOllama(
    model="llama3.2:3b"
)

# -----------------------
# Session State
# -----------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------
# Display Old Messages
# -----------------------
for message in st.session_state.messages:

    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.write(message.content)

    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.write(message.content)

# -----------------------
# Chat Input
# -----------------------
user_input = st.chat_input("Type your message")

if user_input:

    human_message = HumanMessage(content=user_input)

    st.session_state.messages.append(human_message)

    with st.chat_message("user"):
        st.write(user_input)

    response = llm.invoke(st.session_state.messages)

    ai_message = AIMessage(content=response.content)

    st.session_state.messages.append(ai_message)

    with st.chat_message("assistant"):
        st.write(response.content)