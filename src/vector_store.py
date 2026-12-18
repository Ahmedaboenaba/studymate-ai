
import hashlib
import json

from pathlib import Path

from langchain_core.documents import Document
from langchain_chroma import Chroma

from src.embeddings import get_embedding_model


COLLECTION_NAME = "studymate_documents"
VECTORSTORE_PATH = "vectorstore"


def generate_document_id(document: Document) -> str:
    """
    Generate a stable unique ID for each document chunk.
    """

    document_data = {
        "content": document.page_content,
        "metadata": document.metadata
    }

    serialized_data = json.dumps(
        document_data,
        sort_keys=True,
        ensure_ascii=False
    )

    return hashlib.sha256(
        serialized_data.encode("utf-8")
    ).hexdigest()


def build_vector_store(
    chunks: list[Document]
) -> Chroma:
    """
    Generate embeddings and store document chunks in ChromaDB.
    """

    if not chunks:
        raise ValueError("No document chunks provided!")

    # Initialize the embedding model
    embeddings = get_embedding_model()

    # Create or connect to the persistent Chroma collection
    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=VECTORSTORE_PATH
    )

    # Generate stable IDs for chunks
    document_ids = [
        generate_document_id(chunk)
        for chunk in chunks
    ]

    # Store documents and their embeddings
    vector_store.add_documents(
        documents=chunks,
        ids=document_ids
    )

    return vector_store


def get_vector_store() -> Chroma:
    """
    Load an existing persistent ChromaDB collection.
    """

    embeddings = get_embedding_model()

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=VECTORSTORE_PATH
    )

    return vector_store


def rebuild_vector_store(
    chunks: list[Document]
) -> Chroma:
    """
    Delete the existing collection and rebuild it
    using the latest document chunks.
    """

    if not chunks:
        raise ValueError("No document chunks provided!")

    embeddings = get_embedding_model()

    # Open the existing collection
    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=VECTORSTORE_PATH
    )

    # Delete old collection data
    vector_store.delete_collection()

    # Create a fresh collection
    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=VECTORSTORE_PATH
    )

    # Generate stable IDs
    document_ids = [
        generate_document_id(chunk)
        for chunk in chunks
    ]

    # Store the latest chunks
    vector_store.add_documents(
        documents=chunks,
        ids=document_ids
    )

    return vector_store


def search_similar_chunks(
    query: str,
    k: int = 4
) -> list[Document]:
    """
    Retrieve the most relevant document chunks.
    """

    if not query.strip():
        raise ValueError("Search query cannot be empty!")

    if k <= 0:
        raise ValueError("k must be positive!")

    vector_store = get_vector_store()

    results = vector_store.similarity_search(
        query=query,
        k=k
    )

    return results
