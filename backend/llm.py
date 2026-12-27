import ollama

def ask_llm(question, context):

    prompt = f"""
You are a helpful assistant.

Answer ONLY from the context below.

If the answer is not found, say:
"I couldn't find that information in the document."

Context:
{context}

Question:
{question}

Answer:
"""

    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]