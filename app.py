import streamlit as st

from src.pdf_processor import extract_text_from_pdf
from src.text_splitter import split_documents
from src.vector_store import create_vector_store
from src.rag_pipeline import get_rag_response
from src.summarizer import generate_summary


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

/* MAIN BACKGROUND */

.stApp {
    background:
        radial-gradient(
            ellipse at 12% 8%,
            rgba(139, 92, 246, 0.23),
            transparent 38%
        ),
        radial-gradient(
            ellipse at 85% 18%,
            rgba(232, 121, 249, 0.13),
            transparent 35%
        ),
        radial-gradient(
            ellipse at 50% 90%,
            rgba(59, 130, 246, 0.10),
            transparent 45%
        ),
        linear-gradient(
            135deg,
            #090613 0%,
            #100a20 45%,
            #120b24 100%
        );

    color: var(--white);
    font-family: 'DM Sans', sans-serif;
    animation: pageReveal 1.2s ease;
}

/* ANIMATED AMBIENT LIGHT */

.stApp::before {
    content: "";
    position: fixed;
    width: 450px;
    height: 450px;
    top: 10%;
    right: -170px;
    border-radius: 50%;
    background: rgba(192, 132, 252, 0.12);
    filter: blur(110px);
    pointer-events: none;
    z-index: 0;
    animation: dreamyOrb 12s ease-in-out infinite alternate;
}

.stApp::after {
    content: "";
    position: fixed;
    width: 350px;
    height: 350px;
    bottom: 5%;
    left: -150px;
    border-radius: 50%;
    background: rgba(103, 232, 249, 0.08);
    filter: blur(100px);
    pointer-events: none;
    z-index: 0;
    animation: dreamyOrb2 14s ease-in-out infinite alternate;
}

@keyframes pageReveal {
    from {
        opacity: 0;
        filter: blur(5px);
    }
    to {
        opacity: 1;
        filter: blur(0);
    }
}

@keyframes dreamyOrb {
    0% {
        transform: translateY(0) scale(1);
        opacity: 0.5;
    }
    100% {
        transform: translateY(130px) scale(1.4);
        opacity: 1;
    }
}

@keyframes dreamyOrb2 {
    0% {
        transform: translateY(0) scale(1);
    }
    100% {
        transform: translateY(-100px) scale(1.3);
    }
}

/* MAIN CONTENT */

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* TYPOGRAPHY */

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

[data-testid="stMarkdownContainer"] {
    color: #e5dcf5;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background:
        radial-gradient(
            circle at 50% 0%,
            rgba(139, 92, 246, 0.18),
            transparent 45%
        ),
        linear-gradient(
            180deg,
            #171025,
            #100b1e,
            #130c23
        );

    border-right: 1px solid rgba(196, 181, 253, 0.16);
}

[data-testid="stSidebar"] h1 {
    color: #d8b4fe !important;
    font-family: 'Manrope', sans-serif !important;
}

[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #e9d5ff !important;
}

[data-testid="stSidebar"] p {
    color: #b9adcf;
}

/* HERO SECTION */

.hero-container {
    position: relative;
    overflow: hidden;
    padding: 52px 48px;
    margin-bottom: 30px;
    border-radius: 30px;

    background:
        radial-gradient(
            circle at 90% 10%,
            rgba(240, 171, 252, 0.18),
            transparent 35%
        ),
        radial-gradient(
            circle at 10% 90%,
            rgba(103, 232, 249, 0.13),
            transparent 40%
        ),
        linear-gradient(
            135deg,
            rgba(40, 25, 68, 0.96),
            rgba(24, 16, 44, 0.97),
            rgba(31, 20, 55, 0.96)
        );

    border: 1px solid rgba(216, 180, 254, 0.3);

    box-shadow:
        0 20px 60px rgba(0, 0, 0, 0.28),
        0 0 40px rgba(167, 139, 250, 0.10),
        inset 0 0 40px rgba(192, 132, 252, 0.05);

    animation: heroEntrance 1.2s cubic-bezier(.2,.8,.2,1);
}

.hero-container::before {
    content: "✦";
    position: absolute;
    top: 25px;
    right: 65px;
    font-size: 34px;
    color: #f0abfc;
    text-shadow: 0 0 25px #e879f9;
    animation: sparkleFloat 4s ease-in-out infinite;
}

.hero-container::after {
    content: "✧";
    position: absolute;
    bottom: 45px;
    right: 35%;
    font-size: 24px;
    color: #8be9fd;
    text-shadow: 0 0 20px #67e8f9;
    animation: sparkleFloat 5s ease-in-out infinite reverse;
}

@keyframes heroEntrance {
    0% {
        opacity: 0;
        transform: translateY(40px) scale(0.98);
    }
    100% {
        opacity: 1;
        transform: translateY(0) scale(1);
    }
}

@keyframes sparkleFloat {
    0%, 100% {
        transform: translateY(0) rotate(0deg);
        opacity: 0.65;
    }
    50% {
        transform: translateY(-15px) rotate(15deg);
        opacity: 1;
    }
}

/* GLASS CARDS */

[data-testid="stVerticalBlockBorderWrapper"] {
    background:
        linear-gradient(
            145deg,
            rgba(36, 26, 60, 0.78),
            rgba(20, 15, 36, 0.88)
        ) !important;

    border: 1px solid rgba(196, 181, 253, 0.19) !important;
    border-radius: 22px !important;

    box-shadow:
        0 10px 30px rgba(0, 0, 0, 0.18),
        inset 0 0 20px rgba(167, 139, 250, 0.025);

    transition:
        transform 0.35s ease,
        border-color 0.35s ease,
        box-shadow 0.35s ease;

    animation: cardReveal 0.8s ease both;
}

[data-testid="stVerticalBlockBorderWrapper"]:hover {
    transform: translateY(-5px);
    border-color: rgba(216, 180, 254, 0.6) !important;

    box-shadow:
        0 18px 40px rgba(0, 0, 0, 0.28),
        0 0 22px rgba(167, 139, 250, 0.13),
        0 0 35px rgba(240, 171, 252, 0.06);
}

@keyframes cardReveal {
    from {
        opacity: 0;
        transform: translateY(20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* METRIC CARDS */

[data-testid="stMetric"] {
    background:
        radial-gradient(
            circle at 90% 0%,
            rgba(240, 171, 252, 0.10),
            transparent 45%
        ),
        linear-gradient(
            145deg,
            #251a3d,
            #171126
        );

    border: 1px solid rgba(196, 181, 253, 0.24);
    border-radius: 22px;
    padding: 24px 20px;

    box-shadow:
        0 10px 25px rgba(0, 0, 0, 0.2),
        inset 0 0 20px rgba(167, 139, 250, 0.04);

    transition: all 0.35s ease;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-8px) scale(1.02);
    border-color: #d8b4fe;

    box-shadow:
        0 15px 35px rgba(167, 139, 250, 0.17),
        0 0 25px rgba(240, 171, 252, 0.12);
}

[data-testid="stMetricValue"] {
    color: #d8b4fe !important;
    font-family: 'Manrope', sans-serif !important;
    font-weight: 800 !important;
    text-shadow: 0 0 18px rgba(192, 132, 252, 0.18);
}

[data-testid="stMetricLabel"] {
    color: #c4b5d9 !important;
}

/* DREAMY BUTTONS */

div.stButton > button,
[data-testid="stFormSubmitButton"] button {
    position: relative;
    overflow: hidden;
    border-radius: 16px !important;
    border: 1px solid rgba(216, 180, 254, 0.45) !important;

    background:
        linear-gradient(
            115deg,
            #8b5cf6,
            #a855f7,
            #d946ef
        ) !important;

    color: white !important;
    font-weight: 700 !important;
    padding: 12px 20px !important;

    box-shadow:
        0 7px 20px rgba(139, 92, 246, 0.23),
        inset 0 0 10px rgba(255, 255, 255, 0.06);

    transition:
        transform 0.3s ease,
        box-shadow 0.3s ease,
        filter 0.3s ease;
}

div.stButton > button:hover,
[data-testid="stFormSubmitButton"] button:hover {
    transform: translateY(-4px) scale(1.025);
    filter: brightness(1.12);

    box-shadow:
        0 12px 30px rgba(168, 85, 247, 0.35),
        0 0 22px rgba(240, 171, 252, 0.25);

    border-color: #f0abfc !important;
}

div.stButton > button:active,
[data-testid="stFormSubmitButton"] button:active {
    transform: translateY(0) scale(0.97);
}

/* ==========================================================
   CHAT INPUT — FINAL HIGH-CONTRAST FIX
========================================================== */

/* Main chat input container */
[data-testid="stChatInput"] {
    background: #211638 !important;
    background-color: #211638 !important;
    border: 2px solid #c4a7ff !important;
    border-radius: 20px !important;
    box-shadow: 0 0 22px rgba(167, 139, 250, 0.30) !important;
    opacity: 1 !important;
}

/* All internal textarea wrappers */
[data-testid="stChatInput"] > div,
[data-testid="stChatInput"] [data-baseweb="textarea"],
[data-testid="stChatInput"] [data-baseweb="textarea"] > div {
    background: #211638 !important;
    background-color: #211638 !important;
    border: none !important;
    box-shadow: none !important;
    opacity: 1 !important;
}

/* Actual text typing area */
[data-testid="stChatInput"] textarea,
[data-testid="stChatInput"] textarea:focus,
[data-testid="stChatInput"] textarea:hover {
    background: #211638 !important;
    background-color: #211638 !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    caret-color: #f0abfc !important;
    opacity: 1 !important;
    font-size: 16px !important;
    font-weight: 500 !important;
}

/* Placeholder */
[data-testid="stChatInput"] textarea::placeholder {
    color: #d8c5ff !important;
    -webkit-text-fill-color: #d8c5ff !important;
    opacity: 1 !important;
}

/* Send button */
[data-testid="stChatInput"] button {
    background: #a78bfa !important;
    color: #ffffff !important;
    opacity: 1 !important;
    border-radius: 12px !important;
}

/* Focus glow */
[data-testid="stChatInput"]:focus-within {
    border-color: #f0abfc !important;
    box-shadow:
        0 0 22px rgba(167, 139, 250, 0.45),
        0 0 35px rgba(240, 171, 252, 0.20) !important;
}

/* CHAT MESSAGES */

[data-testid="stChatMessage"] {
    background:
        linear-gradient(
            135deg,
            rgba(37, 26, 61, 0.92),
            rgba(23, 17, 40, 0.95)
        );

    border: 1px solid rgba(196, 181, 253, 0.20);
    border-radius: 20px;
    padding: 15px;

    box-shadow: 0 8px 20px rgba(0, 0, 0, 0.12);

    animation: messageReveal 0.5s ease both;
}

@keyframes messageReveal {
    from {
        opacity: 0;
        transform: translateY(12px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* QUIZ RADIO OPTIONS */

[data-testid="stRadio"] {
    background: rgba(32, 23, 52, 0.65);
    border: 1px solid rgba(196, 181, 253, 0.15);
    border-radius: 16px;
    padding: 12px 16px;
    transition: all 0.3s ease;
}

[data-testid="stRadio"]:hover {
    border-color: rgba(216, 180, 254, 0.45);
    box-shadow: 0 0 18px rgba(167, 139, 250, 0.08);
}

[data-testid="stRadio"] label {
    color: #eee5ff !important;
}

/* QUIZ REVIEW EXPANDERS */

[data-testid="stExpander"] {
    background:
        linear-gradient(
            135deg,
            rgba(36, 26, 60, 0.96),
            rgba(23, 16, 42, 0.98)
        ) !important;

    border: 1px solid rgba(196, 181, 253, 0.25) !important;
    border-radius: 18px !important;
    overflow: hidden;
    transition: all 0.3s ease;
}

[data-testid="stExpander"]:hover {
    border-color: #c4b5fd !important;
    box-shadow: 0 0 20px rgba(167, 139, 250, 0.10);
}

[data-testid="stExpander"] summary {
    color: #f0e6ff !important;
}

[data-testid="stExpander"] summary p {
    color: #f0e6ff !important;
    font-weight: 700 !important;
}

[data-testid="stExpander"] [data-testid="stMarkdownContainer"] {
    color: #eee5ff !important;
}

[data-testid="stExpander"] [data-testid="stMarkdownContainer"] p {
    color: #eee5ff !important;
    line-height: 1.8 !important;
}

/* ALERTS */

[data-testid="stAlert"] {
    background: #251a3d !important;
    border: 1px solid rgba(196, 181, 253, 0.30) !important;
    border-radius: 17px !important;
    color: #f0e6ff !important;
    box-shadow: 0 0 15px rgba(167, 139, 250, 0.07);
}

[data-testid="stAlert"] p {
    color: #f0e6ff !important;
    line-height: 1.8 !important;
}

[data-testid="stAlert"] div {
    color: #f0e6ff !important;
}

/* SUMMARY CONTENT */

.summary-card {
    background:
        linear-gradient(
            145deg,
            rgba(37, 26, 61, 0.95),
            rgba(23, 16, 42, 0.98)
        );

    border: 1px solid rgba(196, 181, 253, 0.24);
    border-radius: 24px;
    padding: 30px;
    line-height: 1.9;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.16);
}

/* FILE UPLOADER */

[data-testid="stFileUploader"] {
    background: rgba(29, 20, 48, 0.8);
    border: 1px dashed rgba(192, 132, 252, 0.65);
    border-radius: 20px;
    padding: 15px;
    transition: all 0.35s ease;
}

[data-testid="stFileUploader"]:hover {
    border-color: #f0abfc;
    background: rgba(43, 28, 68, 0.9);
    box-shadow: 0 0 25px rgba(192, 132, 252, 0.12);
}

/* TABS */

[data-testid="stTabs"] button {
    color: #c9b9e7 !important;
    font-weight: 700 !important;
    transition: all 0.3s ease;
}

[data-testid="stTabs"] button:hover {
    color: #f0abfc !important;
    text-shadow: 0 0 15px rgba(240, 171, 252, 0.25);
}

[data-testid="stTabs"] button[aria-selected="true"] {
    color: #e9d5ff !important;
    border-bottom: 3px solid #d8b4fe !important;
}

/* PROGRESS BAR */

[data-testid="stProgressBar"] > div > div {
    background:
        linear-gradient(
            90deg,
            #8b5cf6,
            #d946ef,
            #67e8f9
        );

    background-size: 200% 100%;
    animation: progressDream 4s linear infinite;
}

@keyframes progressDream {
    0% {
        background-position: 0% 50%;
    }
    100% {
        background-position: 200% 50%;
    }
}

/* DIVIDERS */

hr {
    border-color: rgba(196, 181, 253, 0.18) !important;
}

/* SELECT BOXES */

[data-baseweb="select"] > div {
    background: #211638 !important;
    border-color: rgba(196, 181, 253, 0.3) !important;
    border-radius: 13px !important;
}

[data-baseweb="select"] span {
    color: #f0e6ff !important;
}

/* FOOTER */

.footer-text {
    text-align: center;
    color: #a99bbf;
    font-size: 13px;
    padding: 25px;
}

/* REDUCED MOTION */

@media (prefers-reduced-motion: reduce) {
    *,
    *::before,
    *::after {
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: 0.01ms !important;
    }
}

/* RESPONSIVE */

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


def render_source_pages(sources):
    if sources:
        with st.container(border=True):
            st.markdown("📄 **Grounded in your document**")
            st.caption("Retrieved source pages")
            st.write(
                " · ".join(
                    f"Page {page}"
                    for page in sources
                )
            )
    else:
        st.caption("No source pages were returned.")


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
        st.caption("Your learning universe is waiting to be unlocked.")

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
            background: linear-gradient(
                90deg,
                #c4b5fd,
                #f0abfc,
                #8be9fd
            );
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
            background: rgba(167, 139, 250, 0.12);
            border: 1px solid rgba(196, 181, 253, 0.25);
            border-radius: 30px;
            padding: 10px 18px;
            color: #d8b4fe;
            font-size: 13px;
        ">
            📚 Your documents
        </span>

        <span style="
            background: rgba(240, 171, 252, 0.10);
            border: 1px solid rgba(240, 171, 252, 0.25);
            border-radius: 30px;
            padding: 10px 18px;
            color: #f0abfc;
            font-size: 13px;
        ">
            🤖 Your AI companion
        </span>

        <span style="
            background: rgba(103, 232, 249, 0.08);
            border: 1px solid rgba(103, 232, 249, 0.25);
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
        f"🌸 Your study universe is open! Currently learning from: {st.session_state.document_name}"
    )
else:
    st.info(
        "🌙 Welcome, learner! Upload a PDF from the sidebar and let your learning journey begin."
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
        "Ask questions, discover concepts, and understand your study material with AI-powered answers."
    )

    if not st.session_state.processed:
        st.info(
            "🌙 Your AI companion is waiting. Process a PDF first to begin chatting."
        )
    else:
        with st.container(border=True):
            st.markdown(
                f"📚 **Your study source:** {st.session_state.document_name}"
            )
            st.caption(
                "Ask about definitions, concepts, examples, or important points."
            )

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
                        message.get("sources", [])
                    )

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

            with st.chat_message("user", avatar="🧑‍🎓"):
                st.markdown(question)

            with st.chat_message("assistant", avatar="🌙"):
                with st.spinner("✨ Exploring your document..."):
                    try:
                        response = get_rag_response(question)

                        answer = normalize_answer(
                            response.get("answer", "")
                        )

                        sources = response.get("sources", [])

                        st.markdown(answer)
                        render_source_pages(sources)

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
# AI SUMMARY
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
# PRACTICE QUIZ
# ============================================================

with quiz_tab:
    st.markdown(
        "### 🧠 A little challenge for your brain"
    )

    st.caption(
        "Practice, test your understanding, and learn from every answer."
    )

    if not st.session_state.processed:
        st.info(
            "🌙 Upload and process a PDF to unlock your quiz space."
        )
    else:
        questions = [
            {
                "question": (
                    "Which technology is commonly used "
                    "to develop AI applications?"
                ),
                "options": [
                    "Python",
                    "HTML",
                    "CSS",
                    "Photoshop",
                ],
                "answer": "Python",
                "explanation": (
                    "Python is widely used in AI development "
                    "because of its flexible syntax and extensive "
                    "libraries for machine learning and data processing."
                ),
            },
            {
                "question": "What does RAG stand for?",
                "options": [
                    "Random Answer Generation",
                    "Retrieval-Augmented Generation",
                    "Rapid Application Gateway",
                    "Real-time Automated Graphics",
                ],
                "answer": "Retrieval-Augmented Generation",
                "explanation": (
                    "RAG retrieves relevant information from a "
                    "knowledge source and provides it as context "
                    "to an AI model before generating an answer."
                ),
            },
            {
                "question": (
                    "What is the purpose of a vector database?"
                ),
                "options": [
                    "Store images only",
                    "Store and retrieve vector embeddings",
                    "Edit documents",
                    "Create presentations",
                ],
                "answer": "Store and retrieve vector embeddings",
                "explanation": (
                    "Vector databases store embeddings and enable "
                    "similarity-based retrieval."
                ),
            },
        ]

        st.caption(
            "🌸 Sample quiz · Demonstration questions"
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
                    )

            submitted = st.form_submit_button(
                "✨ Submit My Answers",
                type="primary",
                use_container_width=True,
            )

        if submitted:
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

        if st.session_state.quiz_submitted:
            score = st.session_state.quiz_score

            percentage = round(
                score / len(questions) * 100
            )

            st.divider()
            st.markdown("### 🌟 Your learning moment")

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

            st.progress(score / len(questions))

            if score == len(questions):
                st.balloons()
                st.success(
                    "🌸 Perfect score! You're shining bright!"
                )
            elif score >= 2:
                st.success(
                    "✨ Great work! A little review will make you even stronger."
                )
            else:
                st.warning(
                    "🌱 Every mistake is a chance to grow. Explore the explanations below."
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
                    st.html(
                        f"""
                        <div style="
                            background: linear-gradient(
                                135deg,
                                #241936,
                                #1a122c
                            );
                            border: 1px solid rgba(196,181,253,0.3);
                            border-radius: 16px;
                            padding: 22px;
                            margin-bottom: 15px;
                            color: #f7f2ff;
                            font-family: 'DM Sans', sans-serif;
                        ">
                            <div style="
                                color: #d8b4fe;
                                font-weight: 800;
                                font-size: 13px;
                                letter-spacing: 1px;
                                margin-bottom: 10px;
                            ">
                                📘 QUESTION
                            </div>

                            <p style="
                                color: #ffffff;
                                font-size: 17px;
                                font-weight: 600;
                                line-height: 1.8;
                            ">
                                {question["question"]}
                            </p>

                            <hr style="
                                border-color: rgba(196,181,253,0.2);
                                margin: 20px 0;
                            ">

                            <div style="
                                color: #f0abfc;
                                font-weight: 700;
                                font-size: 14px;
                            ">
                                📝 YOUR ANSWER
                            </div>

                            <p style="
                                color: #ffffff;
                                font-size: 15px;
                                line-height: 1.8;
                            ">
                                {selected}
                            </p>

                            <div style="
                                color: #8be9fd;
                                font-weight: 700;
                                font-size: 14px;
                                margin-top: 20px;
                            ">
                                ✅ CORRECT ANSWER
                            </div>

                            <p style="
                                color: #ffffff;
                                font-size: 15px;
                                line-height: 1.8;
                            ">
                                {question["answer"]}
                            </p>

                            <hr style="
                                border-color: rgba(196,181,253,0.2);
                                margin: 20px 0;
                            ">

                            <div style="
                                color: #d8b4fe;
                                font-weight: 800;
                                font-size: 14px;
                                letter-spacing: 1px;
                                margin-bottom: 10px;
                            ">
                                ✨ WHY THIS IS THE ANSWER
                            </div>

                            <p style="
                                color: #f0e6ff;
                                font-size: 15px;
                                line-height: 1.9;
                            ">
                                {question["explanation"]}
                            </p>
                        </div>
                        """
                    )

            if st.button(
                "🌸 Try Again",
                use_container_width=True,
            ):
                st.session_state.quiz_submitted = False
                st.session_state.quiz_answers = {}
                st.session_state.quiz_score = 0

                for index in range(len(questions)):
                    st.session_state.pop(
                        f"question_{index}",
                        None,
                    )

                st.rerun()


# ============================================================
# LEARNING DASHBOARD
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
        st.warning(
            "Demo dashboard data. Persistent learning analytics will be connected in a future implementation."
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "🌷 Topics Covered",
            "5",
        )

        col2.metric(
            "🧠 Quizzes Completed",
            "3",
        )

        col3.metric(
            "✨ Average Quiz Score",
            "75%",
        )

        st.divider()

        left, right = st.columns([1.2, 1])

        with left:
            st.markdown(
                "#### 📚 Your Learning Roadmap"
            )

            topics = [
                ("Artificial Intelligence", "Covered"),
                ("Machine Learning", "Covered"),
                ("Retrieval-Augmented Generation", "Covered"),
                ("Vector Databases", "Revise"),
                ("Prompt Engineering", "Covered"),
            ]

            for topic, state in topics:
                with st.container(border=True):
                    st.write(
                        f"{'🌸' if state == 'Covered' else '✨'} **{topic}**"
                    )
                    st.caption(state)

        with right:
            st.markdown(
                "#### 📈 Your Practice Journey"
            )

            st.bar_chart(
                {
                    "Quiz 1": 60,
                    "Quiz 2": 75,
                    "Quiz 3": 90,
                }
            )

            st.markdown(
                "#### 🎯 A little room to grow"
            )

            with st.container(border=True):
                st.warning("Vector Database Concepts")
                st.caption(
                    "Review how embeddings are stored and retrieved."
                )

            with st.container(border=True):
                st.warning("Retrieval-Augmented Generation")
                st.caption(
                    "Practise explaining the RAG workflow."
                )

        st.markdown(
            "#### 💡 Your next little adventures"
        )

        with st.container(border=True):
            st.write("🌸 Review vector database fundamentals.")
            st.write("✨ Practise understanding RAG workflows.")
            st.write("🌙 Attempt another quiz.")
            st.write("📚 Revisit topics where you made mistakes.")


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
    <div style="
        font-size: 25px;
        margin-bottom: 10px;
    ">
        🌙 ✨ 📚
    </div>

    <strong style="
        font-size: 18px;
        background: linear-gradient(
            90deg,
            #c4b5fd,
            #f0abfc,
            #8be9fd
        );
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