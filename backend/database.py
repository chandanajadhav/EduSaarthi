import chromadb
import uuid

client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_or_create_collection("rag")

def store_chunks(chunks, embeddings, filename):

    ids = [str(uuid.uuid4()) for _ in chunks]

    metadata = [{"source": filename} for _ in chunks]

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadata
    )