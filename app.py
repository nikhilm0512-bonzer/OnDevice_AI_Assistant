
import streamlit as st
import ollama
import time

from similarity_search import search_documents


MODEL_NAME = "llama3.2:3b"

st.set_page_config(
    page_title="University AI Assistant",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 University Handbook AI Assistant")
st.caption("Private, on-device document question answering")

st.info(
    "Ask questions about the university handbook. "
    "Answers are generated using your local AI model."
)

if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if "sources" in message:
            with st.expander("View source pages"):
                for source in message["sources"]:
                    st.write(
                        f"Page {source['page_number']} "
                        f"| Similarity: "
                        f"{source['similarity_score']:.3f}"
                    )


# User question input
question = st.chat_input("Ask something about the handbook...")


if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching handbook and generating answer..."):

            start_time = time.perf_counter()

            results = search_documents(question, top_k=3)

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
2. If the answer is not present, say:
   "This information was not found in the provided handbook."
3. Give a clear and concise answer.
4. Mention the source page number.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}
"""

            response = ollama.chat(
                model=MODEL_NAME,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )

            answer = response["message"]["content"]

            elapsed = time.perf_counter() - start_time

        st.markdown(answer)

        with st.expander("View source pages"):
            for source in results:
                st.write(
                    f"Page {source['page_number']} "
                    f"| Similarity: "
                    f"{source['similarity_score']:.3f}"
                )

        st.caption(f"Response time: {elapsed:.2f} seconds")

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": results
    })
