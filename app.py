import streamlit as st

from src.pdf_processor import extract_text_from_pdf
from src.text_splitter import split_documents
from src.vector_store import create_vector_store
from src.rag_pipeline import get_rag_response
from src.summarizer import generate_summary


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI StudyMate",
    page_icon="📚",
    layout="wide"
)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "processed" not in st.session_state:
    st.session_state.processed = False

if "extracted_pages" not in st.session_state:
    st.session_state.extracted_pages = []

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "quiz_submitted" not in st.session_state:
    st.session_state.quiz_submitted = False

if "quiz_answers" not in st.session_state:
    st.session_state.quiz_answers = {}

if "quiz_score" not in st.session_state:
    st.session_state.quiz_score = 0

if "document_name" not in st.session_state:
    st.session_state.document_name = ""

if "summary" not in st.session_state:
    st.session_state.summary = ""


# --------------------------------------------------
# SIDEBAR - PDF UPLOAD
# --------------------------------------------------

with st.sidebar:

    st.title("📚 AI StudyMate")

    st.caption("Your Personal AI Learning Companion")

    st.divider()

    st.subheader("Upload Study Material")

    uploaded_file = st.file_uploader(
        "Choose a PDF document",
        type=["pdf"]
    )

    if uploaded_file is not None:

        st.info(f"Selected File: {uploaded_file.name}")

        if st.button(
            "Process Document",
            use_container_width=True
        ):

            try:

                with st.spinner("Processing your document..."):

                    extracted_pages = extract_text_from_pdf(
                        uploaded_file
                    )

                    if not extracted_pages:

                        st.error(
                            "No readable text found in this PDF."
                        )

                        st.session_state.processed = False

                    else:

                        chunks = split_documents(
                            extracted_pages
                        )

                        create_vector_store(chunks)

                        st.session_state.extracted_pages = (
                            extracted_pages
                        )

                        st.session_state.processed = True

                        st.session_state.document_name = (
                            uploaded_file.name
                        )

                        st.session_state.chat_history = []

                        st.session_state.summary = ""

                        st.session_state.quiz_submitted = False

                        st.session_state.quiz_answers = {}

                        st.session_state.quiz_score = 0

                        st.success(
                            "Document processed successfully!"
                        )

            except Exception as e:

                st.error(
                    f"Document processing failed: {e}"
                )

                st.session_state.processed = False

    st.divider()

    st.subheader("Document Status")

    if st.session_state.processed:

        st.success("Status: Ready")

        st.write(
            f"📄 {st.session_state.document_name}"
        )

        st.write(
            f"📑 Pages: {len(st.session_state.extracted_pages)}"
        )

    else:

        st.warning("Status: Not Processed")

        st.caption(
            "Upload and process a PDF to begin learning."
        )


# --------------------------------------------------
# MAIN HEADER
# --------------------------------------------------

st.title("📚 AI StudyMate")

st.subheader(
    "Your Personal AI Learning Companion"
)

st.write(
    "Understand your study materials, ask questions, "
    "test your knowledge, and track your learning progress."
)

st.divider()


# --------------------------------------------------
# APPLICATION TABS
# --------------------------------------------------

chat_tab, summary_tab, quiz_tab, dashboard_tab = st.tabs(
    [
        "💬 Chat Q&A",
        "📖 Summary",
        "📝 Quiz",
        "📊 Progress Dashboard"
    ]
)


# --------------------------------------------------
# CHAT Q&A TAB
# --------------------------------------------------

with chat_tab:

    st.header("Ask Questions About Your Document")

    st.write(
        "Ask questions based on your uploaded study material. "
        "AI StudyMate retrieves relevant content and generates "
        "answers grounded in the document."
    )

    if not st.session_state.processed:

        st.info(
            "Please upload and process a PDF to start asking questions."
        )

    else:

        # Display Previous Conversation

        for message in st.session_state.chat_history:

            with st.chat_message(message["role"]):

                st.markdown(message["content"])

                if message["role"] == "assistant":

                    sources = message.get("sources", [])

                    if sources:

                        with st.expander("📄 Source Pages"):

                            st.write(
                                ", ".join(
                                    f"Page {page}"
                                    for page in sources
                                )
                            )

        # Chat Input

        question = st.chat_input(
            "Ask a question about your PDF..."
        )

        if question:

            st.session_state.chat_history.append(
                {
                    "role": "user",
                    "content": question
                }
            )

            with st.chat_message("user"):

                st.markdown(question)

            with st.chat_message("assistant"):

                with st.spinner(
                    "Searching your document and generating an answer..."
                ):

                    try:

                        response = get_rag_response(
                            question
                        )

                        answer = response["answer"]

                        sources = response.get(
                            "sources",
                            []
                        )

                        # Normalize Gemini response content

                        if isinstance(answer, list):

                            answer = "\n".join(
                                str(item.get("text", item))
                                if isinstance(item, dict)
                                else str(item)
                                for item in answer
                            )

                        st.markdown(answer)

                        if sources:

                            st.markdown(
                                "**📄 Source Pages:**"
                            )

                            st.write(
                                ", ".join(
                                    f"Page {page}"
                                    for page in sources
                                )
                            )

                        else:

                            st.caption(
                                "No document source pages were retrieved."
                            )

                        st.session_state.chat_history.append(
                            {
                                "role": "assistant",
                                "content": answer,
                                "sources": sources
                            }
                        )

                    except Exception as e:

                        st.error(
                            f"Unable to generate answer: {e}"
                        )


# --------------------------------------------------
# SUMMARY TAB - GEMINI POWERED
# --------------------------------------------------

with summary_tab:

    st.header("📖 Document Summary")

    st.write(
        "Generate an AI-powered summary of your study material "
        "to understand its main concepts and important points."
    )

    if not st.session_state.processed:

        st.info(
            "Upload and process a PDF to access this section."
        )

    else:

        st.write(
            f"**Document:** {st.session_state.document_name}"
        )

        if st.button(
            "✨ Generate AI Summary",
            use_container_width=False
        ):

            try:

                with st.spinner(
                    "Gemini is analyzing your document and generating a summary..."
                ):

                    summary = generate_summary(
                        st.session_state.extracted_pages
                    )

                    st.session_state.summary = summary

            except Exception as e:

                st.error(
                    f"Unable to generate summary: {e}"
                )

        if st.session_state.summary:

            st.divider()

            st.subheader("📚 Document Overview")

            st.markdown(
                st.session_state.summary
            )

            st.success(
                "AI-powered summary generated successfully!"
            )


# --------------------------------------------------
# QUIZ TAB
# --------------------------------------------------

with quiz_tab:

    st.header("📝 Test Your Knowledge")

    st.write(
        "Attempt the multiple-choice questions, "
        "check your score, and review explanations "
        "to strengthen your understanding."
    )

    if not st.session_state.processed:

        st.info(
            "Upload and process a PDF to access this section."
        )

    else:

        questions = [
            {
                "question": "Which technology is commonly used to develop AI applications?",
                "options": [
                    "Python",
                    "HTML",
                    "CSS",
                    "Photoshop"
                ],
                "answer": "Python",
                "explanation": (
                    "Python is widely used in AI development because "
                    "of its flexible syntax and extensive libraries "
                    "for machine learning and data processing."
                )
            },
            {
                "question": "What does RAG stand for?",
                "options": [
                    "Random Answer Generation",
                    "Retrieval-Augmented Generation",
                    "Rapid Application Gateway",
                    "Real-time Automated Graphics"
                ],
                "answer": "Retrieval-Augmented Generation",
                "explanation": (
                    "RAG retrieves relevant information from a "
                    "knowledge source and provides it as context "
                    "to an AI model before it generates an answer."
                )
            },
            {
                "question": "What is the purpose of a vector database?",
                "options": [
                    "Store images only",
                    "Store and retrieve vector embeddings",
                    "Edit documents",
                    "Create presentations"
                ],
                "answer": "Store and retrieve vector embeddings",
                "explanation": (
                    "Vector databases store embeddings and enable "
                    "similarity-based retrieval, helping applications "
                    "find information related to a query."
                )
            }
        ]

        # QUIZ FORM

        with st.form("quiz_form"):

            for index, question in enumerate(questions):

                st.subheader(
                    f"Question {index + 1}"
                )

                st.write(
                    question["question"]
                )

                selected_answer = st.radio(
                    "Choose your answer:",
                    question["options"],
                    key=f"question_{index}",
                    index=None
                )

                st.session_state.quiz_answers[index] = (
                    selected_answer
                )

                st.divider()

            submitted = st.form_submit_button(
                "Submit Quiz"
            )

            if submitted:

                unanswered = [
                    index + 1
                    for index in range(len(questions))
                    if not st.session_state.quiz_answers.get(index)
                ]

                if unanswered:

                    st.warning(
                        "Please answer all questions before submitting. "
                        f"Unanswered questions: {unanswered}"
                    )

                else:

                    score = 0

                    for index, question in enumerate(questions):

                        if (
                            st.session_state.quiz_answers.get(index)
                            == question["answer"]
                        ):

                            score += 1

                    st.session_state.quiz_score = score

                    st.session_state.quiz_submitted = True

        # QUIZ RESULTS

        if st.session_state.quiz_submitted:

            score = st.session_state.quiz_score

            total_questions = len(questions)

            percentage = (
                score / total_questions
            ) * 100

            st.divider()

            st.subheader("📊 Quiz Results")

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "Your Score",
                    f"{score}/{total_questions}"
                )

            with col2:

                st.metric(
                    "Percentage",
                    f"{percentage:.0f}%"
                )

            with col3:

                st.metric(
                    "Incorrect Answers",
                    total_questions - score
                )

            st.progress(
                score / total_questions
            )

            if score == total_questions:

                st.balloons()

                st.success(
                    "Excellent work! You answered every question correctly."
                )

            elif score >= 2:

                st.success(
                    "Good job! Review your mistakes to improve further."
                )

            else:

                st.warning(
                    "Keep learning! Review the explanations below "
                    "and try again."
                )

            # ANSWER REVIEW

            st.divider()

            st.subheader("📘 Review Your Answers")

            for index, question in enumerate(questions):

                selected_answer = (
                    st.session_state.quiz_answers.get(index)
                )

                correct_answer = question["answer"]

                is_correct = (
                    selected_answer == correct_answer
                )

                with st.expander(
                    f"Question {index + 1}: "
                    f"{'✅ Correct' if is_correct else '❌ Incorrect'}",
                    expanded=not is_correct
                ):

                    st.write(
                        question["question"]
                    )

                    if is_correct:

                        st.success(
                            f"Your answer: {selected_answer}"
                        )

                        st.write(
                            "Great job! You understood this concept correctly."
                        )

                    else:

                        st.error(
                            f"Your answer: {selected_answer}"
                        )

                        st.success(
                            f"Correct answer: {correct_answer}"
                        )

                        st.info(
                            f"**Explanation:** {question['explanation']}"
                        )

            # RETRY QUIZ

            if st.button(
                "🔄 Try Again"
            ):

                st.session_state.quiz_submitted = False

                st.session_state.quiz_answers = {}

                st.session_state.quiz_score = 0

                st.rerun()


# --------------------------------------------------
# PROGRESS DASHBOARD TAB
# --------------------------------------------------

with dashboard_tab:

    st.header("📊 Learning Progress Dashboard")

    st.write(
        "Track learning activity, quiz performance, "
        "and topics that need additional revision."
    )

    if not st.session_state.processed:

        st.info(
            "Upload and process a PDF to access this section."
        )

    else:

        # DEMO LEARNING METRICS

        st.caption(
            "Demo dashboard using sample learning data."
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Topics Covered",
                "5"
            )

        with col2:

            st.metric(
                "Quizzes Completed",
                "3"
            )

        with col3:

            st.metric(
                "Average Quiz Score",
                "75%"
            )

        st.divider()

        # TOPICS COVERED

        st.subheader("📚 Topics Covered")

        topics = [
            "Artificial Intelligence",
            "Machine Learning",
            "Retrieval-Augmented Generation",
            "Vector Databases",
            "Prompt Engineering"
        ]

        for topic in topics:

            st.success(
                f"✔ {topic}"
            )

        st.divider()

        # QUIZ PERFORMANCE

        st.subheader("📈 Quiz Performance")

        quiz_scores = {
            "Quiz 1": 60,
            "Quiz 2": 75,
            "Quiz 3": 90
        }

        st.bar_chart(
            quiz_scores
        )

        st.divider()

        # WEAK AREAS

        st.subheader("🎯 Areas for Improvement")

        weak_topics = [
            "Vector Database Concepts",
            "Retrieval-Augmented Generation"
        ]

        for topic in weak_topics:

            st.warning(
                f"Needs Revision: {topic}"
            )

        st.divider()

        # REVISION RECOMMENDATION

        st.subheader("💡 Recommended Next Steps")

        st.info(
            """
            1. Review vector database fundamentals.
            2. Practise understanding RAG workflows.
            3. Attempt another quiz to evaluate improvement.
            4. Revisit topics where incorrect answers occurred.
            """
        )

        st.caption(
            "Personalized progress tracking and weak-topic "
            "analysis can be connected to stored quiz results "
            "in a future implementation."
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "AI StudyMate | Document Q&A + Learning Companion"
)