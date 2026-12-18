
from pathlib import Path
import html

import streamlit as st

from src.document_loader import load_documents
from src.text_splitter import split_documents
from src.vector_store import rebuild_vector_store
from src.rag_chain import ask_question


# =====================================
# 1. Application Configuration
# =====================================

st.set_page_config(
    page_title="StudyMate AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

DOCUMENTS_PATH = Path("data/documents")


# =====================================
# 2. Custom Styling
# =====================================

st.markdown("""
<style>

/* Main application */
.stApp {
    background-color: #F7F9FC;
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1450px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #F0F3F8;
    border-right: 1px solid #E4E9F0;
}

/* Main headings */
h1, h2, h3 {
    color: #17243A;
}

/* Buttons */
.stButton > button {
    border-radius: 10px;
    font-weight: 600;
    min-height: 42px;
}

/* Chat input */
[data-testid="stChatInput"] {
    border-radius: 14px;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    border-radius: 14px;
    padding: 12px;
    margin-bottom: 12px;
}

/* Metrics */
[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E8EDF4;
    padding: 14px;
    border-radius: 12px;
}

/* Upload area */
[data-testid="stFileUploader"] {
    background: white;
    border-radius: 12px;
}

/* Expander */
[data-testid="stExpander"] {
    border-radius: 10px;
    border-color: #E1E7EF;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# 3. Session State
# =====================================

def initialize_session_state():

    defaults = {
        "documents_processed": False,
        "chat_history": [],
        "processed_files": [],
        "chunk_count": 0
    }

    for key, value in defaults.items():

        if key not in st.session_state:
            st.session_state[key] = value


initialize_session_state()


# =====================================
# 4. Helper Functions
# =====================================

def render_answer(answer: str):

    contains_arabic = any(
        "\u0600" <= char <= "\u06FF"
        for char in answer
    )

    if contains_arabic:

        safe_answer = html.escape(answer)
        safe_answer = safe_answer.replace("\n", "<br>")

        st.markdown(
            f"""
            <div dir="rtl" style="
                text-align: right;
                line-height: 2;
                font-size: 16px;
                padding: 6px 2px;
                color: inherit;
                unicode-bidi: plaintext;
            ">
                {safe_answer}
            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        st.markdown(answer)


def display_sources(sources):

    if not sources:
        return

    with st.expander("📚 View Sources"):

        for index, source in enumerate(sources, start=1):

            st.markdown(
                f"**{index}. {source['file']}**"
            )

            page = source.get("page", "N/A")

            if page != "N/A":
                st.caption(f"Page: {page}")


def process_uploaded_documents(uploaded_files):

    DOCUMENTS_PATH.mkdir(
        parents=True,
        exist_ok=True
    )

    # Remove previous uploaded documents
    for old_file in DOCUMENTS_PATH.iterdir():

        if (
            old_file.is_file()
            and old_file.suffix.lower() in [".pdf", ".txt"]
        ):

            old_file.unlink()

    # Save new uploaded documents
    for uploaded_file in uploaded_files:

        file_path = (
            DOCUMENTS_PATH /
            Path(uploaded_file.name).name
        )

        file_path.write_bytes(
            uploaded_file.getvalue()
        )

    # Load documents
    documents = load_documents(
        str(DOCUMENTS_PATH)
    )

    if not documents:
        raise ValueError(
            "No readable text found in uploaded documents."
        )

    # Split documents
    chunks = split_documents(
        documents,
        chunk_size=1000,
        chunk_overlap=200
    )

    if not chunks:
        raise ValueError(
            "No text chunks were generated."
        )

    # Rebuild vector database
    rebuild_vector_store(chunks)

    # Update session state
    st.session_state.documents_processed = True

    st.session_state.processed_files = [
        file.name for file in uploaded_files
    ]

    st.session_state.chunk_count = len(chunks)

    st.session_state.chat_history = []

    return len(chunks)


# =====================================
# 5. Sidebar - Workspace
# =====================================

with st.sidebar:

    st.markdown("## 🎓 StudyMate AI")

    st.caption("Your Personal Learning Assistant")

    st.divider()

    # Upload section
    st.markdown("### 📂 My Documents")

    uploaded_files = st.file_uploader(
        "Upload course materials",
        type=["pdf", "txt"],
        accept_multiple_files=True,
        help="Upload PDF or TXT files to build your knowledge base."
    )

    if st.button(
        "⚡ Process Documents",
        type="primary",
        use_container_width=True
    ):

        if not uploaded_files:

            st.warning(
                "Please upload at least one document."
            )

        else:

            st.session_state.documents_processed = False
            st.session_state.chat_history = []

            st.session_state.processed_files = []
            st.session_state.chunk_count = 0

            try:

                with st.spinner(
                    "Processing your documents..."
                ):

                    chunks_count = process_uploaded_documents(
                        uploaded_files
                    )

                st.success(
                    "Documents processed successfully!"
                )

                st.toast(
                    f"{chunks_count} chunks generated!",
                    icon="✅"
                )

            except Exception as error:

                st.error(
                    f"Processing failed: {error}"
                )

    st.divider()

    # Knowledge Base
    st.markdown("### 🗂️ Knowledge Base")

    if st.session_state.documents_processed:

        st.success("Knowledge Base Ready")

        st.metric(
            "Processed Files",
            len(st.session_state.processed_files)
        )

        st.metric(
            "Text Chunks",
            st.session_state.chunk_count
        )

        for file_name in st.session_state.processed_files:

            st.markdown(f"📄 `{file_name}`")

    else:

        st.info(
            "Upload and process documents to create your knowledge base."
        )

    st.divider()

    # Chat management
    st.markdown("### 💬 Conversation")

    if st.button(
        "＋ New Chat",
        use_container_width=True
    ):

        st.session_state.chat_history = []

        st.rerun()

    if st.button(
        "🗑️ Clear Knowledge Base",
        use_container_width=True
    ):

        st.session_state.documents_processed = False
        st.session_state.processed_files = []
        st.session_state.chunk_count = 0
        st.session_state.chat_history = []

        st.warning(
            "The current session has been cleared. "
            "Rebuild the knowledge base before asking questions."
        )

    st.divider()

    st.caption("Powered by Python · LangChain · ChromaDB")


# =====================================
# 6. Main Application Header
# =====================================

header_col1, header_col2 = st.columns(
    [4, 1]
)

with header_col1:

    st.title("Your Learning Workspace")

    st.markdown(
        "Ask questions, explore concepts, and learn "
        "directly from your uploaded course materials."
    )

with header_col2:

    if st.session_state.documents_processed:

        st.success("● Ready")

    else:

        st.info("○ No Documents")


st.divider()


# =====================================
# 7. Dashboard Metrics
# =====================================

metric1, metric2, metric3 = st.columns(3)

with metric1:

    st.metric(
        "Uploaded Documents",
        len(st.session_state.processed_files)
    )

with metric2:

    st.metric(
        "Knowledge Chunks",
        st.session_state.chunk_count
    )

with metric3:

    st.metric(
        "Chat Messages",
        len(st.session_state.chat_history)
    )


st.divider()


# =====================================
# 8. Chat Interface
# =====================================

st.markdown("### 💬 Chat with Your Documents")

st.caption(
    "Ask anything about your uploaded learning materials."
)


# Welcome message
if not st.session_state.chat_history:

    if st.session_state.documents_processed:

        st.info(
            "👋 Your documents are ready! "
            "Start asking questions below."
        )

    else:

        st.info(
            "👋 Welcome to StudyMate AI! "
            "Upload and process your documents from the sidebar "
            "to start chatting."
        )


# Display chat history
for message in st.session_state.chat_history:

    with st.chat_message(message["role"]):

        if message["role"] == "assistant":

            render_answer(
                message["content"]
            )

            display_sources(
                message.get("sources", [])
            )

        else:

            st.markdown(
                message["content"]
            )


# =====================================
# 9. User Question Input
# =====================================

question = st.chat_input(
    "Ask anything about your documents...",
    disabled=not st.session_state.documents_processed
)


if question:

    # Save user question
    st.session_state.chat_history.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):

        st.markdown(question)

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner(
            "StudyMate AI is thinking..."
        ):

            try:

                result = ask_question(
                    question=question,
                    k=4
                )

                answer = result["answer"]
                sources = result["sources"]

                render_answer(answer)

                display_sources(sources)

                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as error:

                error_message = (
                    "Sorry, something went wrong. "
                    "Please try again."
                )

                st.error(error_message)

                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": error_message,
                    "sources": []
                })
