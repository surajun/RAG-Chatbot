import os
import streamlit as st

from utils.knowledge_base import (
    upload_and_index,
    get_vector_db
)
from utils.rag_chain import get_answer


# ===========================
# Page Title
# ===========================

st.title("📚 Local RAG Chatbot")


# ===========================
# Load Vector Database
# ===========================

@st.cache_resource
def initialize():

    return get_vector_db()


vector_db = initialize()


# ===========================
# Sidebar - Upload PDF
# ===========================

uploaded_file = st.sidebar.file_uploader(
    "📄 Upload PDF",
    type=["pdf"]
)

# ===========================
# Chat Mode
# ===========================

mode = st.sidebar.radio(
    "💬 Chat Mode",
    [
        "Auto",
        "PDF Only",
        "AI Only"
    ],
    index=0
)

if uploaded_file:

    with st.spinner("Indexing PDF..."):

        added = upload_and_index(uploaded_file)

    if added:

        initialize.clear()

        vector_db = initialize()

        st.sidebar.success(
            "✅ PDF Indexed Successfully!"
        )

    else:

        st.sidebar.warning(
            "⚠️ PDF already exists."
        )


# ===========================
# Sidebar - Current PDFs
# ===========================

st.sidebar.subheader("📂 Current PDFs")

os.makedirs("documents", exist_ok=True)

files = os.listdir("documents")

st.sidebar.metric(
    "Total PDFs",
    len(files)
)

if files:

    for file in files:

        col1, col2 = st.sidebar.columns([4, 1])

        col1.write(f"📄 {file}")

        if col2.button("🗑", key=file):

            from utils.knowledge_base import delete_pdf

            with st.spinner("Deleting PDF..."):

                success = delete_pdf(file)

            if success:

                initialize.clear()

                st.success("PDF deleted successfully.")

                st.rerun()

else:

    st.sidebar.info("No PDF uploaded yet.")

# ===========================
# Chat History
# ===========================

if "messages" not in st.session_state:

    st.session_state.messages = []


# ===========================
# Sidebar - History
# ===========================

st.sidebar.subheader("💬 History")

question_count = 0

for message in st.session_state.messages:

    if message["role"] == "user":

        question_count += 1

        st.sidebar.write(
            f"• {message['content']}"
        )

st.sidebar.metric(
    "Questions Asked",
    question_count
)

if question_count == 0:

    st.sidebar.info(
        "No questions asked yet."
    )


# ===========================
# Clear Chat
# ===========================

if st.sidebar.button("🗑 Clear Chat"):

    st.session_state.messages = []

    st.rerun()


# ===========================
# Previous Messages
# ===========================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.write(message["content"])


# ===========================
# Chat Input
# ===========================

question = st.chat_input(
    "Ask your question..."
)


# ===========================
# Generate Answer
# ===========================

if question:

    with st.chat_message("user"):

        st.write(question)

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.spinner("Thinking..."):

        result = get_answer(
            vector_db,
            question,
            mode
        )

    answer = result["answer"]

    sources = result["sources"]

    with st.chat_message("assistant"):

        st.write(answer)

        if sources:

            st.markdown("### 📚 Sources")

            for source in sources:

                st.write(f"• {source}")

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )