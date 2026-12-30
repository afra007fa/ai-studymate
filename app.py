import streamlit as st

from src.pdf_processor import extract_text_from_pdf
from src.text_splitter import split_documents
from src.vector_store import create_vector_store
from src.rag_pipeline import get_rag_response
from src.summarizer import generate_summary
from src.quiz_generator import generate_quiz

from src.progress_tracker import (
    initialize_database,
    save_quiz_result,
    get_progress_summary,
    get_quiz_history,
)


# ============================================================
# DATABASE INITIALIZATION
# ============================================================

initialize_database()


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI StudyMate | Your Dreamy Study Universe",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# DREAMY GLOBAL CSS
# ============================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #0b0817;
    --surface: #171128;
    --surface2: #211638;
    --purple: #a78bfa;
    --pink: #f0abfc;
    --cyan: #8be9fd;
    --white: #f7f2ff;
    --muted: #b8adc9;
}

.stApp {
    background:
        radial-gradient(ellipse at 12% 8%, rgba(139, 92, 246, 0.23), transparent 38%),
        radial-gradient(ellipse at 85% 18%, rgba(232, 121, 249, 0.13), transparent 35%),
        radial-gradient(ellipse at 50% 90%, rgba(59, 130, 246, 0.10), transparent 45%),
        linear-gradient(135deg, #090613 0%, #100a20 45%, #120b24 100%);
    color: var(--white);
    font-family: 'DM Sans', sans-serif;
    animation: pageReveal 1.2s ease;
}

@keyframes pageReveal {
    from { opacity: 0; filter: blur(5px); }
    to { opacity: 1; filter: blur(0); }
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, h4 {
    font-family: 'Manrope', sans-serif !important;
    color: #f5efff !important;
    letter-spacing: -0.5px;
}

p {
    color: #d5cbe8;
    line-height: 1.75;
}

label {
    color: #e3d9f7 !important;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background:
        radial-gradient(circle at 50% 0%, rgba(139, 92, 246, 0.18), transparent 45%),
        linear-gradient(180deg, #171025, #100b1e, #130c23);
    border-right: 1px solid rgba(196, 181, 253, 0.16);
}

[data-testid="stSidebar"] h1 {
    color: #d8b4fe !important;
}

[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #e9d5ff !important;
}

/* HERO */

.hero-container {
    position: relative;
    overflow: hidden;
    padding: 52px 48px;
    margin-bottom: 30px;
    border-radius: 30px;
    background:
        radial-gradient(circle at 90% 10%, rgba(240, 171, 252, 0.18), transparent 35%),
        radial-gradient(circle at 10% 90%, rgba(103, 232, 249, 0.13), transparent 40%),
        linear-gradient(135deg, #281944, #18102c, #1f1437);
    border: 1px solid rgba(216, 180, 254, 0.3);
    box-shadow: 0 20px 60px rgba(0, 0, 0, 0.28);
    animation: heroEntrance 1.2s ease;
}

.hero-container::before {
    content: "✦";
    position: absolute;
    top: 25px;
    right: 65px;
    font-size: 34px;
    color: #f0abfc;
    text-shadow: 0 0 25px #e879f9;
}

@keyframes heroEntrance {
    from { opacity: 0; transform: translateY(30px); }
    to { opacity: 1; transform: translateY(0); }
}

/* GLASS CARDS */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(145deg, rgba(36, 26, 60, 0.9), rgba(20, 15, 36, 0.95)) !important;
    border: 1px solid rgba(196, 181, 253, 0.19) !important;
    border-radius: 22px !important;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.18);
    transition: transform 0.3s ease, border-color 0.3s ease;
}

[data-testid="stVerticalBlockBorderWrapper"]:hover {
    transform: translateY(-4px);
    border-color: rgba(216, 180, 254, 0.6) !important;
}

/* METRICS */

[data-testid="stMetric"] {
    background: linear-gradient(145deg, #251a3d, #171126);
    border: 1px solid rgba(196, 181, 253, 0.24);
    border-radius: 22px;
    padding: 24px 20px;
    box-shadow: 0 10px 25px rgba(0, 0, 0, 0.2);
}

[data-testid="stMetricValue"] {
    color: #d8b4fe !important;
    font-family: 'Manrope', sans-serif !important;
    font-weight: 800 !important;
}

[data-testid="stMetricLabel"] {
    color: #c4b5d9 !important;
}

/* BUTTONS */

div.stButton > button,
[data-testid="stFormSubmitButton"] button {
    border-radius: 16px !important;
    border: 1px solid rgba(216, 180, 254, 0.45) !important;
    background: linear-gradient(115deg, #8b5cf6, #a855f7, #d946ef) !important;
    color: white !important;
    font-weight: 700 !important;
    padding: 12px 20px !important;
    box-shadow: 0 7px 20px rgba(139, 92, 246, 0.23);
    transition: transform 0.3s ease;
}

div.stButton > button:hover,
[data-testid="stFormSubmitButton"] button:hover {
    transform: translateY(-3px);
    filter: brightness(1.12);
}


/* ============================================================
   CHAT MESSAGES — WHITE BACKGROUND, BLACK TEXT
   ============================================================ */

[data-testid="stChatMessage"] {
    background: #ffffff !important;
    background-color: #ffffff !important;
    border: 1px solid #d0c4e0 !important;
    border-radius: 20px !important;
    padding: 18px !important;
    margin: 12px 0 !important;
    box-shadow: 0 5px 18px rgba(0, 0, 0, 0.08) !important;
}

[data-testid="stChatMessage"] [data-testid="stChatMessageContent"],
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"],
[data-testid="stChatMessage"] [data-testid="stElementContainer"] {
    background: #ffffff !important;
    background-color: #ffffff !important;
}

[data-testid="stChatMessage"] * {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    opacity: 1 !important;
}

[data-testid="stChatMessage"] [data-testid="stVerticalBlockBorderWrapper"] {
    background: #ffffff !important;
    background-color: #ffffff !important;
    border: 1px solid #d0c4e0 !important;
    box-shadow: none !important;
}

/* CHAT INPUT */

[data-testid="stChatInput"],
[data-testid="stChatInput"] > div,
[data-testid="stChatInput"] form,
[data-testid="stChatInput"] [data-baseweb="textarea"],
[data-testid="stChatInput"] [data-baseweb="base-input"] {
    background: #ffffff !important;
    background-color: #ffffff !important;
}

[data-testid="stChatInput"] textarea,
[data-testid="stChatInput"] textarea:focus {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    caret-color: #000000 !important;
    background: #ffffff !important;
    background-color: #ffffff !important;
    opacity: 1 !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #555555 !important;
    -webkit-text-fill-color: #555555 !important;
    opacity: 1 !important;
}

[data-testid="stChatInput"] {
    border: 2px solid #c4a7ff !important;
    border-radius: 20px !important;
    overflow: hidden !important;
}

[data-testid="stChatInput"] button {
    color: #000000 !important;
}


/* ============================================================
   ALL DIALOGUE BOXES AND NOTIFICATIONS
   WHITE BACKGROUND + BLACK TEXT
   ============================================================ */

[data-testid="stAlert"],
[data-testid="stAlert"] > div,
[data-testid="stAlert"] [data-testid="stMarkdownContainer"],
[data-testid="stAlert"] [data-testid="stAlertContent"],
div[data-baseweb="notification"],
div[data-baseweb="notification"] > div {
    background: #ffffff !important;
    background-color: #ffffff !important;
    border-radius: 17px !important;
}

[data-testid="stAlert"] *,
div[data-baseweb="notification"] * {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    opacity: 1 !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] div,
[data-testid="stAlert"] li,
[data-testid="stAlert"] strong,
[data-testid="stAlert"] em,
div[data-baseweb="notification"] p,
div[data-baseweb="notification"] span {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}

[data-testid="stAlert"] {
    border: 1px solid #d0c4e0 !important;
    border-radius: 17px !important;
    box-shadow: 0 5px 18px rgba(0, 0, 0, 0.08) !important;
}


/* QUIZ OPTIONS */

[data-testid="stRadio"] {
    background: rgba(32, 23, 52, 0.65);
    border: 1px solid rgba(196, 181, 253, 0.15);
    border-radius: 16px;
    padding: 12px 16px;
}

[data-testid="stRadio"] label {
    color: #eee5ff !important;
}

/* EXPANDERS */

[data-testid="stExpander"] {
    background: linear-gradient(135deg, #241a3c, #17102a) !important;
    border: 1px solid rgba(196, 181, 253, 0.25) !important;
    border-radius: 18px !important;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p {
    color: #f0e6ff !important;
}

[data-testid="stExpander"] [data-testid="stMarkdownContainer"],
[data-testid="stExpander"] [data-testid="stMarkdownContainer"] p {
    color: #eee5ff !important;
}

/* FILE UPLOADER */

[data-testid="stFileUploader"] {
    background: rgba(29, 20, 48, 0.8);
    border: 1px dashed rgba(192, 132, 252, 0.65);
    border-radius: 20px;
    padding: 15px;
}

/* TABS */

[data-testid="stTabs"] button {
    color: #c9b9e7 !important;
    font-weight: 700 !important;
}

[data-testid="stTabs"] button:hover {
    color: #f0abfc !important;
}

[data-testid="stTabs"] button[aria-selected="true"] {
    color: #e9d5ff !important;
    border-bottom: 3px solid #d8b4fe !important;
}

/* PROGRESS */

[data-testid="stProgressBar"] > div > div {
    background: linear-gradient(90deg, #8b5cf6, #d946ef, #67e8f9);
}

hr {
    border-color: rgba(196, 181, 253, 0.18) !important;
}

[data-baseweb="select"] > div {
    background: #211638 !important;
    border-color: rgba(196, 181, 253, 0.3) !important;
    border-radius: 13px !important;
}

[data-baseweb="select"] span {
    color: #f0e6ff !important;
}

@media (max-width: 768px) {
    .hero-container {
        padding: 30px 24px;
        border-radius: 22px;
    }

    [data-testid="stMetric"] {
        padding: 15px;
    }
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# SESSION STATE
# ============================================================

DEFAULTS = {
    "processed": False,
    "extracted_pages": [],
    "chat_history": [],
    "quiz_submitted": False,
    "quiz_answers": {},
    "quiz_score": 0,
    "document_name": "",
    "summary": "",
    "quiz_questions": [],
    "quiz_saved": False,
}

for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def normalize_answer(answer):
    if isinstance(answer, list):
        return "\n".join(
            str(item.get("text", item))
            if isinstance(item, dict)
            else str(item)
            for item in answer
        )

    return str(answer)


def reset_document_state():
    st.session_state.processed = False
    st.session_state.extracted_pages = []
    st.session_state.document_name = ""
    st.session_state.chat_history = []
    st.session_state.summary = ""
    st.session_state.quiz_submitted = False
    st.session_state.quiz_answers = {}
    st.session_state.quiz_score = 0
    st.session_state.quiz_questions = []
    st.session_state.quiz_saved = False


def reset_quiz_state():
    st.session_state.quiz_submitted = False
    st.session_state.quiz_answers = {}
    st.session_state.quiz_score = 0
    st.session_state.quiz_saved = False

    for index in range(20):
        st.session_state.pop(f"question_{index}", None)


def render_source_pages(sources, answer=""):
    """
    Display source pages only when the answer is supported
    by the uploaded document.

    Hide source information when the RAG fallback is returned.
    """

    fallback_message = "Sorry, this is not in the uploaded notes."

    if normalize_answer(answer).strip() == fallback_message:
        return

    if sources:
        with st.container(border=True):
            st.markdown("📄 **Grounded in your document**")
            st.caption("Retrieved source pages")
            st.write(
                " · ".join(f"Page {page}" for page in sources)
            )


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:
    st.markdown("# 🌙 StudyMate")
    st.caption("YOUR LITTLE UNIVERSE OF LEARNING")
    st.divider()

    st.markdown("### 📤 Upload your material")

    uploaded_file = st.file_uploader(
        "Choose a study PDF",
        type=["pdf"],
        help="Upload a PDF to begin learning.",
    )

    if uploaded_file:
        st.caption(f"Selected: **{uploaded_file.name}**")

        if st.button(
            "✨ Begin My Study Journey",
            type="primary",
            use_container_width=True,
        ):
            try:
                with st.status(
                    "Preparing your study universe...",
                    expanded=True,
                ) as status:

                    st.write("📖 Reading your PDF...")

                    extracted_pages = extract_text_from_pdf(
                        uploaded_file
                    )

                    if not extracted_pages:
                        status.update(
                            label="No readable text found",
                            state="error",
                        )
                        st.error("This PDF contains no readable text.")
                        st.session_state.processed = False

                    else:
                        st.write("✂️ Organizing your study material...")

                        chunks = split_documents(extracted_pages)

                        st.write("🪄 Creating your AI study index...")

                        create_vector_store(chunks)

                        st.session_state.extracted_pages = extracted_pages
                        st.session_state.processed = True
                        st.session_state.document_name = uploaded_file.name
                        st.session_state.chat_history = []
                        st.session_state.summary = ""
                        st.session_state.quiz_submitted = False
                        st.session_state.quiz_answers = {}
                        st.session_state.quiz_score = 0
                        st.session_state.quiz_questions = []
                        st.session_state.quiz_saved = False

                        status.update(
                            label="Your study space is ready!",
                            state="complete",
                            expanded=False,
                        )

                if st.session_state.processed:
                    st.success("Your document is ready! ✨")
                    st.rerun()

            except Exception as error:
                st.session_state.processed = False
                st.error(f"Processing failed: {error}")

    if st.button(
        "🧹 Clear document",
        use_container_width=True,
    ):
        reset_document_state()
        st.rerun()

    st.divider()

    st.markdown("### 📘 Your Study Space")

    if st.session_state.processed:
        st.success("✨ Ready to learn")

        st.markdown(
            f"**{st.session_state.document_name}**"
        )

        st.caption(
            f"{len(st.session_state.extracted_pages)} pages · "
            f"{sum(len(page['text'].split()) for page in st.session_state.extracted_pages):,} words"
        )

    else:
        st.warning("🌙 Waiting for your first PDF")
        st.caption(
            "Your learning universe is waiting to be unlocked."
        )

    st.divider()
    st.caption("Gemini AI · RAG · PDF Learning")


# ============================================================
# HERO SECTION
# ============================================================

st.html("""
<div class="hero-container">

    <div style="
        color: #d8b4fe;
        font-size: 12px;
        letter-spacing: 4px;
        font-weight: 800;
        text-transform: uppercase;
    ">
        ✨ YOUR PERSONAL AI LEARNING UNIVERSE
    </div>

    <h1 style="
        color: #f7f2ff;
        font-size: clamp(34px, 5vw, 56px);
        margin-top: 25px;
        line-height: 1.2;
        font-weight: 800;
        font-family: 'Manrope', sans-serif;
    ">
        Make learning<br>
        <span style="
            background: linear-gradient(90deg, #c4b5fd, #f0abfc, #8be9fd);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        ">
            your favorite feeling.
        </span>
    </h1>

    <p style="
        color: #d2c4e8;
        font-size: 17px;
        line-height: 1.9;
        max-width: 720px;
    ">
        A cozy little space where your study materials become
        intelligent answers, beautiful revision notes,
        and interactive learning adventures.
    </p>

    <div style="
        margin-top: 28px;
        display: flex;
        flex-wrap: wrap;
        gap: 12px;
    ">

        <span style="
            background: rgba(167,139,250,0.12);
            border: 1px solid rgba(196,181,253,0.25);
            border-radius: 30px;
            padding: 10px 18px;
            color: #d8b4fe;
            font-size: 13px;
        ">
            📚 Your documents
        </span>

        <span style="
            background: rgba(240,171,252,0.10);
            border: 1px solid rgba(240,171,252,0.25);
            border-radius: 30px;
            padding: 10px 18px;
            color: #f0abfc;
            font-size: 13px;
        ">
            🤖 Your AI companion
        </span>

        <span style="
            background: rgba(103,232,249,0.08);
            border: 1px solid rgba(103,232,249,0.25);
            border-radius: 30px;
            padding: 10px 18px;
            color: #8be9fd;
            font-size: 13px;
        ">
            ✨ Your learning journey
        </span>

    </div>
</div>
""")

if st.session_state.processed:
    st.success(
        f"🌸 Your study universe is open! Currently learning from: "
        f"{st.session_state.document_name}"
    )

else:
    st.info(
        "🌙 Welcome, learner! Upload a PDF from the sidebar "
        "and let your learning journey begin."
    )


# ============================================================
# DOCUMENT STATISTICS
# ============================================================

total_pages = (
    len(st.session_state.extracted_pages)
    if st.session_state.processed
    else 0
)

total_words = (
    sum(
        len(page["text"].split())
        for page in st.session_state.extracted_pages
    )
    if st.session_state.processed
    else 0
)

questions_asked = sum(
    1
    for message in st.session_state.chat_history
    if message["role"] == "user"
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "📚 Study Document",
        "Ready" if st.session_state.processed else "Waiting",
    )

with col2:
    st.metric(
        "📄 Pages Explored",
        f"{total_pages:,}",
    )

with col3:
    st.metric(
        "📝 Words Discovered",
        f"{total_words:,}",
    )

with col4:
    st.metric(
        "💬 Questions Asked",
        questions_asked,
    )

st.divider()


# ============================================================
# NAVIGATION TABS
# ============================================================

chat_tab, summary_tab, quiz_tab, dashboard_tab = st.tabs(
    [
        "💬 Ask StudyMate",
        "📖 Dreamy Study Notes",
        "🧠 Quiz & Practice",
        "🌟 Learning Dashboard",
    ]
)


# ============================================================
# CHAT Q&A
# ============================================================

with chat_tab:

    st.markdown("### 💬 Let's explore your document")

    st.caption(
        "Ask questions, discover concepts, and understand "
        "your study material with AI-powered answers."
    )

    if not st.session_state.processed:

        st.info(
            "🌙 Your AI companion is waiting. "
            "Process a PDF first to begin chatting."
        )

    else:

        with st.container(border=True):

            st.markdown(
                f"📚 **Your study source:** "
                f"{st.session_state.document_name}"
            )

            st.caption(
                "Ask about definitions, concepts, examples, "
                "or important points."
            )

        # DISPLAY CHAT HISTORY

        for message in st.session_state.chat_history:

            avatar = (
                "🧑‍🎓"
                if message["role"] == "user"
                else "🌙"
            )

            with st.chat_message(
                message["role"],
                avatar=avatar,
            ):

                st.markdown(message["content"])

                if message["role"] == "assistant":

                    render_source_pages(
                        message.get("sources", []),
                        message.get("content", ""),
                    )

        # CHAT INPUT

        question = st.chat_input(
            "✨ Ask something about your study material..."
        )

        if question:

            st.session_state.chat_history.append(
                {
                    "role": "user",
                    "content": question,
                }
            )

            with st.chat_message(
                "user",
                avatar="🧑‍🎓",
            ):
                st.markdown(question)

            with st.chat_message(
                "assistant",
                avatar="🌙",
            ):

                with st.spinner(
                    "✨ Exploring your document..."
                ):

                    try:

                        response = get_rag_response(question)

                        answer = normalize_answer(
                            response.get("answer", "")
                        )

                        sources = response.get("sources", [])

                        st.markdown(answer)

                        render_source_pages(sources, answer)

                        st.session_state.chat_history.append(
                            {
                                "role": "assistant",
                                "content": answer,
                                "sources": sources,
                            }
                        )

                    except Exception as error:

                        st.error(
                            f"Unable to generate answer: {error}"
                        )


# ============================================================
# SUMMARY TAB
# ============================================================

with summary_tab:
    st.markdown(
        "### 📖 Turn your document into beautiful revision notes"
    )

    st.caption(
        "Let Gemini organize your study material into meaningful, student-friendly notes."
    )

    if not st.session_state.processed:
        st.info(
            "✨ Upload and process a PDF to create your personalized revision notes."
        )

    else:
        with st.container(border=True):
            st.markdown(
                f"📚 **{st.session_state.document_name}**"
            )

            st.write(
                "Your AI study companion will identify important concepts and organize them into a structured summary."
            )

        if st.button(
            "🌸 Create My Study Summary",
            type="primary",
            use_container_width=True,
        ):
            try:
                with st.spinner(
                    "🌙 Gemini is creating your study notes..."
                ):
                    st.session_state.summary = generate_summary(
                        st.session_state.extracted_pages
                    )

            except Exception as error:
                st.error(
                    f"Summary generation failed: {error}"
                )

        if st.session_state.summary:
            st.divider()

            st.markdown(
                "#### ✨ Your personalized revision notes"
            )

            with st.container(border=True):
                st.markdown(st.session_state.summary)

            st.success(
                "Your study summary is ready! Happy revising. 🌸"
            )


# ============================================================
# PRACTICE QUIZ — AI GENERATED FROM PDF
# ============================================================

with quiz_tab:
    st.markdown(
        "### 🧠 A little challenge for your brain"
    )

    st.caption(
        "Generate questions from your uploaded PDF, test your understanding, and learn from every answer."
    )

    if not st.session_state.processed:
        st.info(
            "🌙 Upload and process a PDF to unlock your quiz space."
        )

    else:
        with st.container(border=True):
            st.markdown(
                f"📚 **Quiz source:** {st.session_state.document_name}"
            )

            st.caption(
                "Your questions will be generated using the content of this document."
            )

        if st.button(
            "✨ Generate Quiz From My PDF",
            type="primary",
            use_container_width=True,
        ):
            try:
                with st.spinner(
                    "🌙 Gemini is preparing your personalized quiz..."
                ):
                    generated_questions = generate_quiz(
                        st.session_state.extracted_pages,
                        number_of_questions=5,
                    )

                    st.session_state.quiz_questions = generated_questions
                    reset_quiz_state()

                st.success(
                    "Your personalized quiz is ready! 🌸"
                )

                st.rerun()

            except Exception as error:
                st.error(
                    f"Quiz generation failed: {error}"
                )

        questions = st.session_state.quiz_questions

        if not questions:
            st.info(
                "✨ Click the button above to generate your first PDF-based quiz."
            )

        else:
            st.caption(
                f"🌸 AI-generated quiz · {len(questions)} questions · Based on your uploaded PDF"
            )

            with st.form("studymate_quiz_form"):

                for index, question in enumerate(questions):

                    with st.container(border=True):

                        st.markdown(
                            f"**🌷 QUESTION {index + 1} / {len(questions)}**"
                        )

                        st.write(question["question"])

                        st.radio(
                            "Choose your answer",
                            question["options"],
                            key=f"question_{index}",
                            index=None,
                            disabled=st.session_state.quiz_submitted,
                        )

                submitted = st.form_submit_button(
                    "✨ Submit My Answers",
                    type="primary",
                    use_container_width=True,
                    disabled=st.session_state.quiz_submitted,
                )

            # PROCESS ANSWERS

            if submitted and not st.session_state.quiz_submitted:

                answers = {
                    index: st.session_state.get(
                        f"question_{index}"
                    )
                    for index in range(len(questions))
                }

                unanswered = [
                    index + 1
                    for index, answer in answers.items()
                    if not answer
                ]

                if unanswered:
                    st.warning(
                        f"Please answer all questions. Missing: {unanswered}"
                    )

                else:
                    score = sum(
                        answers[index] == question["answer"]
                        for index, question in enumerate(questions)
                    )

                    st.session_state.quiz_answers = answers
                    st.session_state.quiz_score = score
                    st.session_state.quiz_submitted = True

                    incorrect_topics = [
                        question.get("topic", "General")
                        for index, question in enumerate(questions)
                        if answers[index] != question["answer"]
                    ]

                    try:
                        save_quiz_result(
                            document_name=st.session_state.document_name,
                            score=score,
                            total_questions=len(questions),
                            incorrect_topics=incorrect_topics,
                        )

                        st.session_state.quiz_saved = True

                    except Exception as error:
                        st.error(
                            f"Your score was calculated, but saving progress failed: {error}"
                        )

                    st.rerun()

            # DISPLAY RESULTS

            if st.session_state.quiz_submitted:

                score = st.session_state.quiz_score

                percentage = round(
                    score / len(questions) * 100
                )

                st.divider()

                st.markdown(
                    "### 🌟 Your learning moment"
                )

                result1, result2, result3 = st.columns(3)

                result1.metric(
                    "Your Score",
                    f"{score}/{len(questions)}",
                )

                result2.metric(
                    "Accuracy",
                    f"{percentage}%",
                )

                result3.metric(
                    "Questions to Review",
                    len(questions) - score,
                )

                st.progress(
                    score / len(questions)
                )

                if score == len(questions):
                    st.balloons()

                    st.success(
                        "🌸 Perfect score! You're shining bright!"
                    )

                elif score >= len(questions) / 2:
                    st.success(
                        "✨ Great work! A little review will make you even stronger."
                    )

                else:
                    st.warning(
                        "🌱 Every mistake is a chance to grow. Explore the explanations below."
                    )

                if st.session_state.quiz_saved:
                    st.success(
                        "Your quiz result has been saved to your learning progress. 💜"
                    )

                st.markdown(
                    "### 💜 Let's learn from your answers"
                )

                for index, question in enumerate(questions):

                    selected = st.session_state.quiz_answers.get(index)

                    correct = (
                        selected == question["answer"]
                    )

                    with st.expander(
                        f"{'🌟' if correct else '🌱'} Question {index + 1} — {'Correct!' if correct else 'Review this answer'}",
                        expanded=not correct,
                    ):

                        st.markdown(
                            f"**📘 Question:** {question['question']}"
                        )

                        st.markdown(
                            f"**📝 Your answer:** {selected}"
                        )

                        st.markdown(
                            f"**✅ Correct answer:** {question['answer']}"
                        )

                        st.markdown(
                            f"**✨ Explanation:** {question['explanation']}"
                        )

                        if question.get("topic"):
                            st.caption(
                                f"📚 Topic: {question['topic']}"
                            )

                if st.button(
                    "🌸 Try Again",
                    use_container_width=True,
                ):
                    reset_quiz_state()
                    st.rerun()


# ============================================================
# LEARNING DASHBOARD — SQLITE PROGRESS
# ============================================================

with dashboard_tab:

    st.markdown(
        "### 🌟 Your learning universe"
    )

    st.caption(
        "A little look at your learning activity and the topics you can explore next."
    )

    if not st.session_state.processed:

        st.info(
            "🌙 Process a PDF to open your learning dashboard."
        )

    else:

        try:
            progress = get_progress_summary(
                st.session_state.document_name
            )

            history = get_quiz_history(
                st.session_state.document_name
            )

            total_quizzes = progress.get("total_quizzes", 0)

            average_score = progress.get("average_score", 0)

            weak_topics = progress.get("weak_topics", [])

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "🌷 Topics Covered",
                len(
                    set(
                        question.get("topic", "General")
                        for question in st.session_state.quiz_questions
                    )
                ) if st.session_state.quiz_questions else 0,
            )

            col2.metric(
                "🧠 Quizzes Completed",
                total_quizzes,
            )

            col3.metric(
                "✨ Average Quiz Score",
                f"{average_score:.1f}%",
            )

            st.divider()

            left, right = st.columns([1.2, 1])

            # LEARNING ROADMAP

            with left:

                st.markdown(
                    "#### 📚 Your Learning Roadmap"
                )

                if weak_topics:

                    st.markdown(
                        "Topics that need a little more practice:"
                    )

                    for topic in weak_topics:

                        with st.container(border=True):

                            st.write(
                                f"🌱 **{topic}**"
                            )

                            st.caption(
                                "Review this topic to strengthen your understanding."
                            )

                elif total_quizzes > 0:

                    st.success(
                        "🌸 No weak topics recorded. Keep practising!"
                    )

                else:

                    st.info(
                        "Complete a quiz to start building your learning roadmap."
                    )

            # PRACTICE JOURNEY

            with right:

                st.markdown(
                    "#### 📈 Your Practice Journey"
                )

                if history:

                    chart_data = {
                        f"Quiz {index + 1}": item["percentage"]
                        for index, item in enumerate(history)
                    }

                    st.bar_chart(chart_data)

                else:

                    st.info(
                        "Your quiz scores will appear here after your first attempt."
                    )

                st.markdown(
                    "#### 🎯 A little room to grow"
                )

                if weak_topics:

                    for topic in weak_topics:

                        with st.container(border=True):

                            st.warning(topic)

                            st.caption(
                                "Revisit this topic in your uploaded notes."
                            )

                else:

                    with st.container(border=True):

                        st.write(
                            "✨ Your learning journey is just beginning."
                        )

            st.divider()

            # QUIZ HISTORY

            st.markdown(
                "#### 📝 Your Quiz History"
            )

            if history:

                for index, attempt in enumerate(history):

                    with st.container(border=True):

                        st.write(
                            f"🌸 **Quiz {index + 1}**"
                        )

                        st.write(
                            f"Score: {attempt['score']}/{attempt['total_questions']}"
                        )

                        st.write(
                            f"Accuracy: {attempt['percentage']:.1f}%"
                        )

                        st.caption(
                            str(attempt.get("attempted_at", ""))
                        )

            else:

                st.info(
                    "No quiz attempts yet. Generate a quiz and submit your answers to begin tracking progress."
                )

            # NEXT LEARNING ACTIONS

            st.markdown(
                "#### 💡 Your next little adventures"
            )

            with st.container(border=True):

                st.write(
                    "🌸 Review the topics where you made mistakes."
                )

                st.write(
                    "✨ Generate another quiz from your document."
                )

                st.write(
                    "🌙 Improve your previous quiz score."
                )

                st.write(
                    "📚 Revisit important concepts in your PDF."
                )

        except Exception as error:

            st.error(
                f"Unable to load your learning progress: {error}"
            )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.html("""
<div style="
    text-align: center;
    color: #b8a9d1;
    padding: 35px 20px;
    font-size: 13px;
    line-height: 2;
">

    <div style="font-size: 25px; margin-bottom: 10px;">
        🌙 ✨ 📚
    </div>

    <strong style="
        font-size: 18px;
        background: linear-gradient(90deg, #c4b5fd, #f0abfc, #8be9fd);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    ">
        AI StudyMate
    </strong>

    <br>

    Your Dreamy Document Q&A + Learning Companion

    <br><br>

    <span style="
        color: #d8b4fe;
        letter-spacing: 2px;
    ">
        LEARN · DREAM · DISCOVER · GROW
    </span>

    <br>

    Made for curious minds and beautiful learning journeys. 💜

</div>
""")