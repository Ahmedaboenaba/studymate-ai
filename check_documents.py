
from src.document_loader import load_documents

# Load documents from the documents directory
documents = load_documents("data/documents")

print("\n" + "=" * 50)
print("DOCUMENT LOADING RESULTS")
print("=" * 50)

print(f"\nTotal Documents Loaded: {len(documents)}")

# Display information about each document
for index, document in enumerate(documents, start=1):

    print(f"\nDocument #{index}")

    print("Source:", document.metadata.get("source"))
    print("Page:", document.metadata.get("page", "N/A"))
    print("Type:", document.metadata.get("file_type"))

    print("\nContent Preview:")
    print(document.page_content[:200])

    print("-" * 50)
