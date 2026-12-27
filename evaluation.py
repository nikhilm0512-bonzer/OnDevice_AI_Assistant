
import csv
import time
import psutil
import ollama

from similarity_search import search_documents

MODEL_NAME = "llama3.2:3b"


def ask_assistant(question):

    results = search_documents(question, top_k=5)

    context = ""

    for result in results:
        context += (
            f"\n[Source: Page {result['page_number']}]\n"
            f"{result['text']}\n"
        )

    prompt = f"""
You are a university handbook assistant.

Answer using ONLY the provided document context.

Rules:
1. Do not invent facts.
2. If information is not available, say:
   "This information was not found in the provided handbook."
3. Mention source page numbers.
4. Keep answers concise.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}
"""

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"], results


# Load test questions
with open("evaluation_questions.txt", "r", encoding="utf-8") as file:
    questions = [
        line.strip().split(". ", 1)[1]
        for line in file
        if ". " in line
    ]

results_data = []

print("\nStarting evaluation of 25 questions...\n")

for i, question in enumerate(questions, start=1):

    memory_before = psutil.virtual_memory().used

    start_time = time.perf_counter()

    answer, sources = ask_assistant(question)

    latency = time.perf_counter() - start_time

    memory_after = psutil.virtual_memory().used

    memory_used_mb = (memory_after - memory_before) / (1024 * 1024)

    source_pages = ", ".join(
        str(source["page_number"]) for source in sources
    )

    results_data.append({
        "Question": question,
        "Answer": answer,
        "Source Pages": source_pages,
        "Latency (seconds)": round(latency, 2),
        "System Memory Change (MB)": round(memory_used_mb, 2)
    })

    print(f"Question {i}/{len(questions)} completed")
    print("Latency:", round(latency, 2), "seconds")
    print("-" * 50)


# Save results
with open("evaluation_results.csv", "w", newline="", encoding="utf-8-sig") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "Question",
            "Answer",
            "Source Pages",
            "Latency (seconds)",
            "System Memory Change (MB)"
        ]
    )

    writer.writeheader()
    writer.writerows(results_data)


print("\nEvaluation completed!")
print("Total questions:", len(results_data))
print("Results saved in evaluation_results.csv")
