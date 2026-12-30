import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

from src.vector_store import load_vector_store


load_dotenv()

FALLBACK_MESSAGE = "Sorry, this is not in the uploaded notes."


def get_rag_response(question):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in .env file.")

    vector_store = load_vector_store()

    relevant_chunks = vector_store.similarity_search(
        question,
        k=3
    )

    if not relevant_chunks:
        return {
            "answer": FALLBACK_MESSAGE,
            "sources": []
        }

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

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=api_key,
        temperature=0.2
    )

    prompt = ChatPromptTemplate.from_template(
        """
        You are AI StudyMate, an educational learning assistant.

        Answer using ONLY information explicitly available
        in the document context.

        Never use outside knowledge or invent information.

        If the answer cannot be found in the context,
        respond with exactly:
        Sorry, this is not in the uploaded notes.

        Do not add any other explanation to that fallback message.

        Include relevant page references when answering
        questions supported by the context.

        Document Context:
        {context}

        Student Question:
        {question}

        Answer:
        """
    )

    chain = prompt | llm

    response = chain.invoke({
        "context": context,
        "question": question
    })

    # Safely handle both string and list responses
    content = response.content

    if isinstance(content, list):
        answer_parts = []

        for item in content:
            if isinstance(item, str):
                answer_parts.append(item)
            elif isinstance(item, dict):
                text = item.get("text", "")
                if text:
                    answer_parts.append(text)

        answer = " ".join(answer_parts).strip()

    else:
        answer = str(content).strip()

    if not answer:
        answer = FALLBACK_MESSAGE

    return {
        "answer": answer,
        "sources": sources
    }