
import html
from pathlib import Path

import streamlit as st

from src.document_loader import load_documents
from src.text_splitter import split_documents
from src.vector_store import rebuild_vector_store
from src.rag_chain import ask_question


# =====================================
# Render Answer Function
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
                padding: 8px 4px;
            ">
                {safe_answer}
            </div>
            """,
            unsafe_allow_html=True
        )

    else:
        st.markdown(answer)

# =====================================
# 1. Application Configuration
# =====================================

st.set_page_config(
    page_title="StudyMate AI",
    page_icon="🎓",
    layout="wide"
)

DOCUMENTS_PATH = Path("data/documents")


# =====================================
# 2. Session State Initialization
# =====================================

if "documents_processed" not in st.session_state:
    st.session_state.documents_processed = False

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# =====================================
# 3. Application Header
# =====================================

st.title("🎓 StudyMate AI")

st.caption(
    "Your Personal Course Documents Assistant"
)

st.divider()


# =====================================
# 4. Document Upload Section
# =====================================

st.header("📂 Upload Your Documents")

uploaded_files = st.file_uploader(
    "Choose your course documents",
    type=["pdf", "txt"],
    accept_multiple_files=True
)


if st.button("Process Documents", type="primary"):

    if not uploaded_files:
        st.warning("Please upload at least one document.")

    else:

        # Invalidate the previous document session
        st.session_state.documents_processed = False
        st.session_state.chat_history = []

        DOCUMENTS_PATH.mkdir(
            parents=True,
            exist_ok=True
        )

        try:
            with st.spinner("Processing your documents..."):

                # Remove previously uploaded PDF and TXT files
                for old_file in DOCUMENTS_PATH.iterdir():
                    if (
                        old_file.is_file()
                        and old_file.suffix.lower() in [".pdf", ".txt"]
                    ):
                        old_file.unlink()

                # Save newly uploaded files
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
                        "No readable text found in the uploaded documents."
                    )

                # Split documents into chunks
                chunks = split_documents(
                    documents,
                    chunk_size=1000,
                    chunk_overlap=200
                )

                # Rebuild vector database
                rebuild_vector_store(chunks)

            st.session_state.documents_processed = True

            st.success(
                f"Successfully processed {len(uploaded_files)} uploaded files!"
            )

            st.info(
                f"Generated {len(chunks)} text chunks."
            )

        except Exception as error:
            st.error(f"Document processing failed: {error}")


# =====================================
# 5. Chat Interface
# =====================================

st.divider()

st.header("💬 Chat with Your Documents")

if st.session_state.documents_processed:

    st.success("Your documents are ready! Ask any question.")

else:

    st.info(
        "Please upload and process your documents before asking questions."
    )


# =====================================
# 6. Display Previous Messages
# =====================================

for message in st.session_state.chat_history:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant" and message.get("sources"):

            with st.expander("📚 View Sources"):

                for source in message["sources"]:

                    st.markdown(
                        f"- **File:** {source['file']} | "
                        f"**Page:** {source['page']}"
                    )


# =====================================
# 7. User Question Input
# =====================================

question = st.chat_input(
    "Ask anything about your documents...",
    disabled=not st.session_state.documents_processed
)


if question:

    # Display and save user message
    st.session_state.chat_history.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Generate assistant response
    with st.chat_message("assistant"):

        with st.spinner("StudyMate AI is thinking..."):

            try:

                result = ask_question(
                    question=question,
                    k=4
                )

                answer = result["answer"]
                sources = result["sources"]

                render_answer(answer)

                if sources:

                    with st.expander("📚 View Sources"):

                        for source in sources:

                            st.markdown(
                                f"- **File:** {source['file']} | "
                                f"**Page:** {source['page']}"
                            )

                # Save assistant response
                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as error:

                error_message = (
                    f"Sorry, something went wrong: {error}"
                )

                st.error(error_message)

                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": error_message,
                    "sources": []
                })


