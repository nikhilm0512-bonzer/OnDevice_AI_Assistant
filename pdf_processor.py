
import pymupdf


def extract_text_from_pdf(pdf_path):
    """
    Extract text from a PDF while preserving page numbers.
    """

    document = pymupdf.open(pdf_path)

    extracted_pages = []

    for page_number, page in enumerate(document, start=1):

        text = page.get_text("text")

        if text.strip():
            extracted_pages.append({
                "page_number": page_number,
                "text": text.strip()
            })

    document.close()

    return extracted_pages


if __name__ == "__main__":

    pdf_path = input("Enter PDF file path: ")

    pages = extract_text_from_pdf(pdf_path)

    print("\nPDF processing completed!")
    print("Total pages containing text:", len(pages))

    if pages:
        print("\nFirst page extracted text:\n")
        print(pages[0]["text"][:1000])
