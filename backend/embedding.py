from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def create_embeddings(chunks):
    return model.encode(chunks).tolist()

def question_embedding(question):
    return model.encode([question])[0].tolist()