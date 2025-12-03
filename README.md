# 📄 Policy Agent – Secure RAG-based Document Intelligence System (MCP-ready)

A lightweight, modular **Retrieval-Augmented Generation (RAG)** system for secure PDF-based question answering.  
Built with **Streamlit**, **ChromaDB**, **LangChain**, and **OpenAI GPT-4o-mini**, with encrypted document chunk storage and pluggable reasoning pipelines.

---

# 🟦 Overview

- Upload PDFs → extract → chunk → **encrypt** → embed → store → query.
- Answers questions directly from the uploaded documents with a **RAG pipeline**.
- Uses **OpenAI `text-embedding-3-small`** + **GPT-4o-mini** for retrieval & reasoning.
- Includes optional authentication + environment-based feature toggles.
- Project is structured cleanly for extension, production migration, or MCP integration.

---

# 🚀 Features

### 🟢 Core Capabilities
- Upload PDF documents through a clean Streamlit UI.
- Extract text from PDFs (digital PDFs supported).
- Split text into semantic chunks for efficient retrieval.
- **Encrypt chunks using Fernet (AES-128 symmetric encryption).**
- Generate embeddings using **OpenAI `text-embedding-3-small`**.
- Store encrypted chunks + embeddings in **ChromaDB** (local vector DB).
- Retrieve context using cosine similarity search.
- Generate intelligent answers with **GPT-4o-mini**.
- Provide reasoning layer for more accurate responses.

### 🔐 Security Features
- Encrypted storage of all document chunks.
- API keys loaded securely through `.env`.
- Minimal-sensitive metadata stored.
- Optional simple authentication support.

### 2. Set environment variables in `.env`
```bash
# .env file contents:
OPENAI_API_KEY=sk-xxxx
ENCRYPTION_KEY=<fernet-key>
AUTH_COOKIE_KEY=secret




---

# 🗄️ Database Architecture (ChromaDB)

Your project uses **ChromaDB** as the vector store. A vector DB allows storing:

### What is stored?
Each document chunk is stored with:

| Field | Description |
|------|-------------|
| `id` | unique id (ex: `filename_12`) |
| `document` | **Encrypted chunk text (Fernet cipher)** |
| `embedding` | Embedding vector from OpenAI |
| `metadata` | filename, index, etc. (safe metadata only) |

### Why encryption?
Even if vectorstore files leak:

- Encrypted text cannot be read
- Embeddings don't reveal raw content

### Indexing method
ChromaDB automatically builds:

- Approximate Nearest Neighbor index (ANN)
- Cosine similarity search

This makes retrieval **fast**, even for large PDFs.

---

# 🧩 Internal Modules (Project APIs)

These are the internal functions acting like your project's “API endpoints.”

### `pdf_reader.py`
```python
extract_text_from_pdf(file_path)


# ⚡ Quick Start

### Requirements  
- Python **3.10+**
- OpenAI **Classic API key (`sk-...`)**
- Fernet encryption key

### 1. Create virtual environment (Windows PowerShell)
```bash
py -3.11 -m venv venv
venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

 
 # Optional: set additional env vars to enable/disable features
 # See `config.py` for more details on available options
```

### 2. Run app locally
```bash
streamlit run main.py --server.port <port> [--auth.username <username>] [--auth.password <password>]
```
useername = "admin"
password = "1234"
