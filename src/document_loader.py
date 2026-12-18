
from pathlib import Path

from pypdf import PdfReader
from langchain_core.documents import Document


def load_pdf(file_path: str) -> list[Document]:
    """
    Extract text from a PDF file.
    Each PDF page will be represented as a Document object.
    """

    documents = []

    pdf_path = Path(file_path)
    reader = PdfReader(str(pdf_path))

    for page_number, page in enumerate(reader.pages, start=1):

        # Extract text from the current page
        text = page.extract_text() or ""

        # Skip pages without extractable text
        if not text.strip():
            continue

        # Create a Document object
        document = Document(
            page_content=text,
            metadata={
                "source": pdf_path.name,
                "page": page_number,
                "file_type": "pdf"
            }
        )

        documents.append(document)

    return documents


def load_text_file(file_path: str) -> list[Document]:
    """
    Load a plain text file as a Document object.
    """

    text_path = Path(file_path)

    text = text_path.read_text(encoding="utf-8")

    document = Document(
        page_content=text,
        metadata={
            "source": text_path.name,
            "file_type": "txt"
        }
    )

    return [document]


def load_documents(directory: str) -> list[Document]:
    """
    Load all supported documents from a directory.
    Supported formats: PDF and TXT.
    """

    documents = []

    directory_path = Path(directory)

    if not directory_path.exists():
        raise FileNotFoundError(
            f"Directory not found: {directory}"
        )

    for file_path in sorted(directory_path.rglob("*")):

        if not file_path.is_file():
            continue

        try:

            if file_path.suffix.lower() == ".pdf":
                loaded_documents = load_pdf(str(file_path))

            elif file_path.suffix.lower() == ".txt":
                loaded_documents = load_text_file(str(file_path))

            else:
                continue

            documents.extend(loaded_documents)

            print(
                f"Loaded: {file_path.name} "
                f"({len(loaded_documents)} documents)"
            )

        except Exception as error:

            print(
                f"Failed to load {file_path.name}: {error}"
            )

    return documents
