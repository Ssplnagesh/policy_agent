# import os
# import chromadb
# from langchain_community.embeddings import OpenAIEmbeddings

# def init_chroma(persist_directory="vectorstore"):
#     client = chromadb.PersistentClient(path=persist_directory)
#     if "policy_collection" not in [c.name for c in client.list_collections()]:
#         collection = client.create_collection("policy_collection")
#     else:
#         collection = client.get_collection("policy_collection")
#     return collection

# def store_embeddings(collection, chunks, file_path):
#     embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
#     vectors = embeddings.embed_documents(chunks)
#     for i, chunk in enumerate(chunks):
#         collection.add(
#             ids=[f"{os.path.basename(file_path)}_{i}"],
#             documents=[chunk],
#             embeddings=[vectors[i]]
#         )

# def query_chunks(collection, query, n_results=4):
#     embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
#     q_emb = embeddings.embed_query(query)
#     results = collection.query(query_embeddings=[q_emb], n_results=n_results)
#     return results["documents"][0]



from cryptography.fernet import Fernet
import os
import chromadb
from langchain_community.embeddings import OpenAIEmbeddings

def init_chroma(persist_directory="vectorstore"):
    client = chromadb.PersistentClient(path=persist_directory)
    if "policy_collection" not in [c.name for c in client.list_collections()]:
        collection = client.create_collection("policy_collection")
    else:
        collection = client.get_collection("policy_collection")
    return collection

def store_embeddings(collection, chunks, file_path):
    key = os.getenv("ENCRYPTION_KEY")
    fernet = Fernet(key)
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    vectors = embeddings.embed_documents(chunks)
    for i, chunk in enumerate(chunks):
        encrypted_chunk = fernet.encrypt(chunk.encode()).decode()
        collection.add(
            ids=[f"{os.path.basename(file_path)}_{i}"],
            documents=[encrypted_chunk],
            embeddings=[vectors[i]]
        )

def query_chunks(collection, query, n_results=4):
    key = os.getenv("ENCRYPTION_KEY")
    fernet = Fernet(key)
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    q_emb = embeddings.embed_query(query)
    results = collection.query(query_embeddings=[q_emb], n_results=n_results)
    decrypted_docs = [fernet.decrypt(d.encode()).decode() for d in results["documents"][0]]
    return decrypted_docs
