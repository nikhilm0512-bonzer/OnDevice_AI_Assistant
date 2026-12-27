# On-Device AI Assistant

A local document question-answering application built using Retrieval-Augmented Generation (RAG), Python, Ollama, and Streamlit.

## Project Overview

The application allows users to ask questions about PDF documents and receive context-based answers with source-page references.

It uses a locally running Large Language Model (LLM) to generate answers using relevant document content.

## Features

- PDF text extraction using PyMuPDF.
- Text chunking with overlapping segments.
- Text embedding generation using Sentence Transformers.
- Semantic similarity search using NumPy.
- Local answer generation using Llama 3.2 3B and Ollama.
- Interactive Streamlit interface.
- Source-page references in answers.
- CSV-based evaluation workflow.
- University ranking prototype using selected NIRF 2025 scores.

## Technology Stack

- Python
- Streamlit
- PyMuPDF
- Sentence Transformers
- NumPy
- Pandas
- Ollama
- Llama 3.2 3B

## Project Structure

```text
OnDevice_AI_Assistant/
│
├── app.py
├── pdf_processor.py
├── text_chunker.py
├── embedding_generator.py
├── similarity_search.py
├── rag_assistant.py
├── evaluation.py
├── evaluation_analysis.py
├── evaluation_questions.txt
├── evaluation_results.csv
├── evaluation_review.csv
├── ranking.py
├── university_rankings.csv
├── top5_universities.png
├── chunks.json
├── embeddings.npy
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd OnDevice_AI_Assistant
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install streamlit pymupdf sentence-transformers ollama pandas numpy psutil matplotlib
```

Install and run Ollama, then download the model:

```bash
ollama pull llama3.2:3b
```

## Run the Application

```bash
streamlit run app.py
```

## Evaluation

A 25-question evaluation dataset and CSV-based evaluation workflow have been created. Manual review of correctness and hallucination is a pending improvement.

## University Ranking Prototype

A separate Python script compares 21 selected institutions using NIRF 2025 overall scores and generates a CSV ranking and top-five visualization.

## Future Improvements

- Improve retrieval accuracy.
- Complete systematic evaluation.
- Compare different chunk sizes and retrieval settings.
- Optimize response latency and memory usage.
- Improve document support and user experience.

## Author

Developed as an AI/ML project using Python and open-source technologies.