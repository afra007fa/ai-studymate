from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings


COLLECTION_NAME = "ai_studymate_documents"
PERSIST_DIRECTORY = "./data/chroma_db"


def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


def create_vector_store(chunks):
    """
    Create a fresh vector store for the currently uploaded PDF.
    Remove previous document vectors to prevent mixing PDFs.
    """

    embeddings = get_embeddings()

    # Connect to the existing collection.
    existing_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=PERSIST_DIRECTORY
    )

    # Remove previous document collection.
    existing_store.delete_collection()

    # Create a fresh collection using the current PDF.
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        persist_directory=PERSIST_DIRECTORY
    )

    return vector_store


def load_vector_store():
    """
    Load the existing ChromaDB vector store.
    """

    embeddings = get_embeddings()

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=PERSIST_DIRECTORY
    )

    return vector_store