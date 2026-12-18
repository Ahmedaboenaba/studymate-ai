
from langchain_openai import OpenAIEmbeddings

from src.config import (
    OPENAI_API_KEY,
    EMBEDDING_MODEL
)


def get_embedding_model() -> OpenAIEmbeddings:
    """
    Initialize and return the OpenAI Embedding Model.
    """

    if not OPENAI_API_KEY:
        raise ValueError("OpenAI API Key is missing!")

    embeddings = OpenAIEmbeddings(
        model=EMBEDDING_MODEL,
        api_key=OPENAI_API_KEY
    )

    return embeddings
