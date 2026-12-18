# 🎓 StudyMate AI
### Your Personal AI-Powered Course Documents Assistant

StudyMate AI is an AI-powered document assistant that allows users to upload their course materials, ask questions about their content, and receive context-aware answers supported by relevant document sources.

Built using Retrieval-Augmented Generation (RAG), StudyMate AI combines semantic search with Large Language Models to make learning materials easier to explore and understand.

---

## ✨ Features

- **Document Upload:** Upload multiple PDF and TXT files.
- **Document Processing:** Extract text and split documents into manageable chunks.
- **Semantic Search:** Retrieve relevant information based on meaning rather than exact keyword matching.
- **AI-Powered Q&A:** Ask natural-language questions about uploaded documents.
- **Source Attribution:** Display the source files and page numbers associated with retrieved information.
- **Arabic & English Support:** Support questions and answers in both languages.
- **Interactive Chat Interface:** Chat with your uploaded course materials through a Streamlit interface.
- **Persistent Vector Storage:** Store document embeddings using ChromaDB.

## 🏗️ System Architecture

StudyMate AI follows a Retrieval-Augmented Generation (RAG) architecture.

1. **Document Loading:** Extract text from uploaded PDF and TXT files.
2. **Text Chunking:** Divide extracted content into smaller overlapping chunks.
3. **Embedding Generation:** Convert text chunks into numerical vector representations.
4. **Vector Storage:** Store embeddings, document content, and metadata in ChromaDB.
5. **Semantic Retrieval:** Retrieve the most relevant chunks for a user's question.
6. **Answer Generation:** Provide the retrieved context and user question to an LLM.
7. **Source Attribution:** Return the generated answer alongside its supporting document sources.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web interface |
| LangChain | LLM and RAG orchestration |
| OpenAI API | Language model and embeddings |
| ChromaDB | Vector database |
| PyPDF | PDF text extraction |
| RecursiveCharacterTextSplitter | Document chunking |

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or later (verify against the project's tested Python version).
- An OpenAI API key.
- Internet connection for API requests.

### 1. Clone the Repository

```bash
git clone https://github.com/Ahmedaboenaba/studymate-ai.git
cd studymate-ai
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS**
```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a template.

Add your API configuration:

```env
OPENAI_API_KEY=your_openai_api_key
MODEL_NAME=your_supported_chat_model
EMBEDDING_MODEL=text-embedding-3-small
```

Replace the placeholder with your own API key and a chat model available to your API account.

**Important:** Never commit your `.env` file or expose your API key publicly.

### 5. Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

## 💬 How to Use

1. Launch StudyMate AI.
2. Upload one or more PDF or TXT course documents.
3. Click **Process Documents**.
4. Wait until document processing and embedding generation finish.
5. Start asking questions through the chat interface.
6. Review generated answers and their supporting sources.

## ⚙️ Configuration

The application uses environment variables to configure its API connection and models.

| Variable | Description |
|---|---|
| `OPENAI_API_KEY` | OpenAI API authentication key |
| `MODEL_NAME` | Chat model used for answer generation |
| `EMBEDDING_MODEL` | Embedding model used for semantic search |

## 🧪 Testing

The project includes development and testing scripts for document loading, chunking, vector storage, semantic retrieval, and RAG answer generation.

Run an individual test script from the project root, for example:

```bash
python check_rag.py
```

Use the test scripts available in the repository and follow their corresponding requirements.

## ⚠️ Current Limitations

- The system retrieves information from uploaded documents rather than searching the public internet.
- Scanned PDFs may require OCR before their text can be extracted.
- The current application uses session-based chat history.
- Answers depend on the quality and availability of information in the uploaded documents.
- API usage may incur costs according to the selected models and account pricing.

## 🔮 Future Improvements

- Context-aware conversational memory.
- Persistent user chat history.
- User-specific document collections.
- Document management and deletion.
- OCR support for scanned documents.
- Improved retrieval quality and evaluation.
- Multi-user authentication and deployment.

## 🤝 Contributing

Contributions, bug reports, and feature suggestions are welcome.

1. Fork the repository.
2. Create a new feature branch.
3. Implement your changes.
4. Test your implementation.
5. Submit a pull request.

## 📄 License

See the `LICENSE` file for licensing information.

---

**StudyMate AI — Making your learning materials easier to explore.**