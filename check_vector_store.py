
from src.document_loader import load_documents
from src.text_splitter import split_documents
from src.vector_store import (
    build_vector_store,
    search_similar_chunks
)


# Step 1: Load documents
documents = load_documents("data/documents")

print(f"\nOriginal Documents: {len(documents)}")


# Step 2: Split documents
chunks = split_documents(
    documents,
    chunk_size=1000,
    chunk_overlap=200
)

print(f"Generated Chunks: {len(chunks)}")


# Step 3: Generate embeddings and store chunks
print("\nBuilding Vector Database...")

vector_store = build_vector_store(chunks)

print("Vector Database created successfully!")


# Step 4: Test semantic search
query = "What is Retrieval Augmented Generation?"

print("\nUser Query:", query)

results = search_similar_chunks(
    query=query,
    k=4
)


# Step 5: Display retrieved results
print("\n" + "=" * 60)
print("RETRIEVAL RESULTS")
print("=" * 60)

for index, result in enumerate(results, start=1):

    print(f"\nResult #{index}")

    print("Source:", result.metadata.get("source"))
    print("Page:", result.metadata.get("page", "N/A"))

    print("\nRetrieved Content:")
    print(result.page_content)

    print("-" * 60)
