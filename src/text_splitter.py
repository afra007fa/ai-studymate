from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


def split_documents(extracted_pages):
    """
    Split extracted PDF pages into smaller text chunks
    while preserving page numbers.
    """

    documents = []

    for page in extracted_pages:
        document = Document(
            page_content=page["text"],
            metadata={"page": page["page"]}
        )
        documents.append(document)

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", " ", ""]
    )

    chunks = text_splitter.split_documents(documents)

    return chunks