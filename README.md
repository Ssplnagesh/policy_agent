# Policy Agent RAG Project

This project is a **document-based question answering system** using **Streamlit**, **LangChain**, **OpenAI Embeddings**, and **ChromaDB**.  
It reads PDFs, splits them into encrypted chunks, stores them in a vector database, and answers questions using RAG (Retrieval-Augmented Generation).

---

## **Features**

- Upload PDF files and store their embeddings securely.
- Encrypt document chunks with `Fernet`.
- Use OpenAI `text-embedding-3-small` for embeddings.
- Query documents with natural language questions.
- Generate answers with OpenAI GPT-4o-mini.
- Simple Streamlit UI for interaction.

---

## **Requirements**

- Python 3.10+
- Install dependencies:

```bash
pip install -r requirements.txt
