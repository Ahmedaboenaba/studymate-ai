
from src.document_loader import load_documents
from src.text_splitter import split_documents


# Step 1: Load original documents
documents = load_documents("data/documents")

print(f"\nOriginal Documents: {len(documents)}")


# Step 2: Split documents into chunks
chunks = split_documents(
    documents,
    chunk_size=1000,
    chunk_overlap=200
)

print(f"Generated Chunks: {len(chunks)}")


# Step 3: Inspect the generated chunks
for chunk in chunks:

    print("\n" + "=" * 60)

    print("Chunk Index:", chunk.metadata["chunk_index"])
    print("Source:", chunk.metadata.get("source"))
    print("Page:", chunk.metadata.get("page", "N/A"))

    print("Chunk Length:", len(chunk.page_content))

    print("\nChunk Content:")
    print(chunk.page_content[:300])

    print("=" * 60)
