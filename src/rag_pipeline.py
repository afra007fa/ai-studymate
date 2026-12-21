import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

from src.vector_store import load_vector_store


load_dotenv()


def get_rag_response(question):
    """
    Retrieve relevant document content and generate
    an answer using Gemini.
    """

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in .env file.")

    # Load the existing ChromaDB vector store
    vector_store = load_vector_store()

    # Retrieve the three most relevant chunks
    relevant_chunks = vector_store.similarity_search(
        question,
        k=3
    )

    if not relevant_chunks:
        return {
            "answer": "I couldn't find relevant information in the uploaded document.",
            "sources": []
        }

    # Prepare context and page references
    context_parts = []
    sources = []

    for chunk in relevant_chunks:
        page_number = chunk.metadata.get("page", "Unknown")

        context_parts.append(
            f"[Page {page_number}]\n{chunk.page_content}"
        )

        if page_number not in sources:
            sources.append(page_number)

    context = "\n\n".join(context_parts)

    # Initialize Gemini
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=api_key,
        temperature=0.2
    )

    # Create the prompt
    prompt = ChatPromptTemplate.from_template(
        """
        You are AI StudyMate, an educational learning assistant.

        Answer the student's question using ONLY the
        information provided in the document context.

        If the answer is not available in the context,
        clearly say that the document does not contain
        enough information to answer the question.

        Include relevant page references in your answer.

        Document Context:
        {context}

        Student Question:
        {question}

        Answer:
        """
    )

    # Generate response
    chain = prompt | llm

    response = chain.invoke({
        "context": context,
        "question": question
    })

    return {
        "answer": response.content,
        "sources": sources
    }