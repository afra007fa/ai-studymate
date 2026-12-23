import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()


def generate_summary(extracted_pages):
    """
    Generate an AI-powered summary using the uploaded PDF content.
    """

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in .env file.")

    if not extracted_pages:
        raise ValueError("No document content available to summarize.")

    # Combine extracted PDF pages while preserving page numbers.
    document_text = "\n\n".join(
        f"[Page {page['page']}]\n{page['text']}"
        for page in extracted_pages
    )

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=api_key,
        temperature=0.2
    )

    prompt = ChatPromptTemplate.from_template(
        """
        You are AI StudyMate, an intelligent learning companion.

        Generate a clear, well-structured summary of the following
        uploaded PDF document.

        Instructions:
        1. Use only information from the provided document.
        2. Identify the main topic and purpose.
        3. Explain the important concepts in simple language.
        4. Organize the summary using meaningful headings.
        5. Highlight important points and key takeaways.
        6. Preserve important technical terms.
        7. Do not introduce information that is not in the document.
        8. Make the summary useful for student revision.

        Document Content:
        {document}

        Generate the summary:
        """
    )

    chain = prompt | llm

    response = chain.invoke({
        "document": document_text
    })

    # Handle both string and structured Gemini responses.
    if isinstance(response.content, list):
        summary = "\n".join(
            item.get("text", "")
            for item in response.content
            if isinstance(item, dict)
        )
    else:
        summary = str(response.content)

    return summary