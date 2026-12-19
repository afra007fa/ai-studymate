import fitz


def extract_text_from_pdf(uploaded_file):
    """
    Extract text from a PDF and preserve page numbers.
    """

    pdf_document = fitz.open(
        stream=uploaded_file.getvalue(),
        filetype="pdf"
    )

    extracted_pages = []

    for page_number, page in enumerate(pdf_document, start=1):
        text = page.get_text()

        if text.strip():
            extracted_pages.append({
                "page": page_number,
                "text": text
            })

    pdf_document.close()

    return extracted_pages