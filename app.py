import streamlit as st
from src.pdf_processor import extract_text_from_pdf

# Page configuration
st.set_page_config(
    page_title="AI StudyMate",
    page_icon="📚",
    layout="wide"
)

# Application heading
st.title("📚 AI StudyMate")
st.subheader("Your Personal AI Learning Companion")

st.write(
    "Upload your study materials, understand complex topics, "
    "generate quizzes, and improve your learning experience."
)

# PDF uploader
uploaded_file = st.file_uploader(
    "Upload your study PDF",
    type=["pdf"]
)

# Extract PDF text
if uploaded_file is not None:

    st.success(f"Successfully uploaded: {uploaded_file.name}")

    with st.spinner("Extracting text from your PDF..."):

        extracted_pages = extract_text_from_pdf(uploaded_file)

    if extracted_pages:
        st.success(
            f"Successfully extracted text from {len(extracted_pages)} pages!"
        )

        st.subheader("📄 Extracted PDF Content")

        for page in extracted_pages:
            with st.expander(f"Page {page['page']}"):
                st.write(page["text"])

    else:
        st.warning("No readable text was found in this PDF.")
        