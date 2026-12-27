
from pdf_processor import extract_text_from_pdf


def create_chunks(pages, chunk_size=1000, overlap=200):

    chunks = []

    if overlap >= chunk_size:
        raise ValueError("Overlap must be smaller than chunk size.")

    for page in pages:

        text = page["text"]
        page_number = page["page_number"]

        start = 0

        while start < len(text):

            end = start + chunk_size

            chunk_text = text[start:end]

            if chunk_text.strip():
                chunks.append({
                    "page_number": page_number,
                    "text": chunk_text
                })

            start += chunk_size - overlap

    return chunks


if __name__ == "__main__":

    pdf_path = "sym.pdf"

    pages = extract_text_from_pdf(pdf_path)

    chunks = create_chunks(pages)

    print("\nText chunking completed!")
    print("Total PDF pages:", len(pages))
    print("Total chunks created:", len(chunks))

    if chunks:
        print("\nFirst chunk:")
        print(chunks[0]["text"])

        print("\nSource page:", chunks[0]["page_number"])
