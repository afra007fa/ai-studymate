import os
import json
import re

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()


def _extract_response_text(content):
    """Extract text safely from different Gemini response formats."""

    if isinstance(content, str):
        return content.strip()

    if isinstance(content, list):
        text_parts = []

        for item in content:
            if isinstance(item, str):
                text_parts.append(item)

            elif isinstance(item, dict):
                text_value = item.get("text", "")
                if text_value:
                    text_parts.append(str(text_value))

            elif hasattr(item, "text"):
                text_parts.append(str(item.text))

        return "\n".join(text_parts).strip()

    return str(content).strip()


def _parse_json(content):
    """Extract and parse JSON, even if Gemini adds surrounding text."""

    content = _extract_response_text(content)

    if not content:
        raise ValueError("Gemini returned an empty response.")

    # Remove Markdown code fences.
    content = re.sub(
        r"```(?:json)?\s*",
        "",
        content,
        flags=re.IGNORECASE
    )

    content = re.sub(r"\s*```", "", content)

    # Locate the beginning of the JSON object.
    start = content.find("{")

    if start == -1:
        raise ValueError("No JSON object found in Gemini response.")

    # Decode the JSON object, ignoring text after it.
    try:
        quiz_data, _ = json.JSONDecoder().raw_decode(
            content[start:]
        )
    except json.JSONDecodeError as error:
        raise ValueError(
            "Gemini returned an invalid quiz format. Please try again."
        ) from error

    return quiz_data


def _validate_questions(quiz_data, number_of_questions):
    """Validate and normalize the generated questions."""

    if not isinstance(quiz_data, dict):
        raise ValueError("Gemini returned an unexpected quiz structure.")

    questions = quiz_data.get("questions")

    if not isinstance(questions, list):
        raise ValueError("The quiz does not contain a valid question list.")

    if len(questions) != number_of_questions:
        raise ValueError(
            "The generated quiz does not contain the expected "
            "number of questions. Please generate it again."
        )

    validated_questions = []

    for index, question in enumerate(questions, start=1):

        if not isinstance(question, dict):
            raise ValueError(
                f"Question {index} has an invalid format."
            )

        required_fields = [
            "question",
            "options",
            "answer",
            "explanation",
            "topic"
        ]

        for field in required_fields:
            if field not in question:
                raise ValueError(
                    f"Question {index} is missing the '{field}' field."
                )

        question_text = question["question"]
        options = question["options"]
        answer = question["answer"]
        explanation = question["explanation"]
        topic = question["topic"]

        if not isinstance(question_text, str) or not question_text.strip():
            raise ValueError(
                f"Question {index} has invalid question text."
            )

        if not isinstance(options, list) or len(options) != 4:
            raise ValueError(
                f"Question {index} must have exactly four options."
            )

        options = [str(option).strip() for option in options]

        if any(not option for option in options):
            raise ValueError(
                f"Question {index} contains an empty option."
            )

        if not isinstance(answer, str):
            raise ValueError(
                f"Question {index} has an invalid answer."
            )

        # Match the answer without being sensitive to capitalization
        # or accidental surrounding spaces.
        matching_option = next(
            (
                option
                for option in options
                if option.casefold() == answer.strip().casefold()
            ),
            None
        )

        if matching_option is None:
            raise ValueError(
                f"Question {index} has an answer that does not "
                "match any of its four options."
            )

        if not isinstance(explanation, str) or not explanation.strip():
            raise ValueError(
                f"Question {index} has an invalid explanation."
            )

        if not isinstance(topic, str) or not topic.strip():
            topic = "General"

        validated_questions.append({
            "question": question_text.strip(),
            "options": options,
            "answer": matching_option,
            "explanation": explanation.strip(),
            "topic": topic.strip()
        })

    return validated_questions


def generate_quiz(extracted_pages, number_of_questions=5):
    """
    Generate multiple-choice questions using only
    the content of the uploaded PDF.
    """

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY not found in .env file."
        )

    if not extracted_pages:
        raise ValueError(
            "No document content available."
        )

    if not isinstance(number_of_questions, int) or number_of_questions < 1:
        raise ValueError(
            "The number of questions must be a positive integer."
        )

    document_text = "\n\n".join(
        f"[Page {page['page']}]\n{page['text']}"
        for page in extracted_pages
        if page.get("text")
    )

    if not document_text.strip():
        raise ValueError(
            "The uploaded document contains no readable text."
        )

    # Limit input size to keep the request manageable.
    document_text = document_text[:24000]

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=api_key,
        temperature=0.2,
        max_output_tokens=4096
    )

    prompt = ChatPromptTemplate.from_template(
        """
        You are an educational quiz generator.

        Create exactly {number_of_questions} multiple-choice
        questions using ONLY the uploaded document.

        Requirements:
        1. Every question must be based on the document.
        2. Each question must have exactly four options.
        3. Only one option must be correct.
        4. The answer must exactly match one of the four options.
        5. Provide a clear explanation for the correct answer.
        6. Assign a short topic to every question.
        7. Do not introduce outside information.
        8. Avoid duplicate questions.
        9. Return a complete JSON object.
        10. Do not include Markdown, code fences, or text outside JSON.

        Return ONLY valid JSON in this exact format:

        {{
            "questions": [
                {{
                    "question": "Question text",
                    "options": [
                        "Option A",
                        "Option B",
                        "Option C",
                        "Option D"
                    ],
                    "answer": "Correct option",
                    "explanation": "Explanation based on the document",
                    "topic": "Topic name"
                }}
            ]
        }}

        Uploaded Document:
        {document}
        """
    )

    chain = prompt | llm

    response = chain.invoke({
        "document": document_text,
        "number_of_questions": number_of_questions
    })

    quiz_data = _parse_json(response.content)

    questions = _validate_questions(
        quiz_data,
        number_of_questions
    )

    return questions