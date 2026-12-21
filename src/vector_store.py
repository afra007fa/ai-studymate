from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings


def create_vector_store(chunks):
    """
    Convert document chunks into embeddings
    and store them in ChromaDB.
    """

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name="ai_studymate_documents",
        persist_directory="./data/chroma_db"
    )

    return vector_store


def load_vector_store():
    """
    Load an existing ChromaDB vector store.
    """

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = Chroma(
        collection_name="ai_studymate_documents",
        embedding_function=embeddings,
        persist_directory="./data/chroma_db"
    )

    return vector_store