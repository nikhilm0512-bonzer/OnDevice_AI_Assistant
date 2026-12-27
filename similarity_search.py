
import json
import numpy as np
from sentence_transformers import SentenceTransformer


# Load saved chunks
with open("chunks.json", "r", encoding="utf-8") as file:
    chunks = json.load(file)

# Load saved embeddings
embeddings = np.load("embeddings.npy")

# Load the same embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def search_documents(question, top_k=3):

    # Convert user question into a vector
    question_embedding = model.encode(
        question,
        normalize_embeddings=True
    )

    # Compare question with all document chunks
    similarities = np.dot(embeddings, question_embedding)

    # Find the top matching chunks
    best_indices = np.argsort(similarities)[::-1][:top_k]

    results = []

    for index in best_indices:
        results.append({
            "page_number": chunks[index]["page_number"],
            "text": chunks[index]["text"],
            "similarity_score": float(similarities[index])
        })

    return results


if __name__ == "__main__":

    question = input("\nAsk a question about the handbook: ")

    results = search_documents(question)

    print("\nMost relevant results:\n")

    for i, result in enumerate(results, start=1):

        print(f"\nResult {i}")
        print("Page:", result["page_number"])
        print("Similarity:", round(result["similarity_score"], 4))
        print("Text:", result["text"][:500])
        print("-" * 60)
