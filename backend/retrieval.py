from backend.database import collection
from backend.embedding import question_embedding

def retrieve(question):

    embedding = question_embedding(question)

    result = collection.query(
        query_embeddings=[embedding],
        n_results=3
    )

    return result["documents"][0]