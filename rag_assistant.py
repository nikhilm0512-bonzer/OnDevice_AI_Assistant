
import ollama
from similarity_search import search_documents


MODEL_NAME = "llama3.2:3b"


def ask_assistant(question):

    # Retrieve relevant document chunks
    results = search_documents(question, top_k=3)

    context = ""

    for result in results:
        context += (
            f"\n[Source: Page {result['page_number']}]\n"
            f"{result['text']}\n"
        )

    prompt = f"""
You are a university handbook assistant.

Answer the user's question using ONLY the provided document context.

Rules:
1. Do not invent facts.
2. If the answer is not available in the context, clearly say:
   "This information was not found in the provided handbook."
3. Keep the answer simple and clear.
4. Mention the relevant source page number.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}
"""

    # Generate answer using local Ollama model
    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response["message"]["content"], results


if __name__ == "__main__":

    print("\n===================================")
    print("   UNIVERSITY RAG AI ASSISTANT")
    print("===================================")

    while True:

        question = input("\nAsk your question (type exit to stop): ")

        if question.lower() == "exit":
            print("Assistant closed.")
            break

        answer, sources = ask_assistant(question)

        print("\nAI ANSWER:")
        print(answer)

        print("\nSOURCE REFERENCES:")

        for source in sources:
            print(
                f"Page {source['page_number']} "
                f"(Similarity: {source['similarity_score']:.3f})"
            )
