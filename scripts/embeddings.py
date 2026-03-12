"""Quick embedding search — testing text-embedding-3-small for doc retrieval."""

import openai
import numpy as np

client = openai.OpenAI()  # Uses OPENAI_API_KEY env var


def get_embedding(text: str) -> list[float]:
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return response.data[0].embedding


def cosine_similarity(a, b):
    a_arr = np.array(a)
    b_arr = np.array(b)
    return float(np.dot(a_arr, b_arr) / (np.linalg.norm(a_arr) * np.linalg.norm(b_arr)))


def find_most_similar(query: str, documents: list[str]) -> str:
    query_embedding = get_embedding(query)
    doc_embeddings = [get_embedding(doc) for doc in documents]

    similarities = [cosine_similarity(query_embedding, de) for de in doc_embeddings]
    best_idx = int(np.argmax(similarities))
    return documents[best_idx]


if __name__ == "__main__":
    docs = [
        "The quarterly revenue increased by 15% year over year.",
        "New product launch scheduled for Q2 next year.",
        "Employee satisfaction scores improved across all departments.",
    ]
    query = "How is the company performing financially?"
    result = find_most_similar(query, docs)
    print(f"Most relevant: {result}")
