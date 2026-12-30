# 🌙 AI StudyMate – Document Q&A & Learning Companion

<p align="center">
  <b>Your Personal AI-Powered Study Assistant</b>
</p>

<p align="center">
  <a href="https://ai-studymate-afra.streamlit.app/">
    <img src="https://img.shields.io/badge/🚀_Live_Demo-Launch_App-purple?style=for-the-badge" alt="Live Demo">
  </a>
  <img src="https://img.shields.io/badge/Python-3.14-blue?style=for-the-badge&logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Framework-Streamlit-red?style=for-the-badge&logo=streamlit" alt="Streamlit">
  <img src="https://img.shields.io/badge/AI-Google_Gemini-4285F4?style=for-the-badge&logo=google" alt="Gemini">
</p>

## 📌 Project Overview

AI StudyMate is an AI-powered document-based learning companion that helps students understand, revise, and interact with their study materials.

Users can upload PDF documents and interact with their content through an intelligent question-answering system, generate summaries, take AI-generated quizzes, and monitor their learning progress.

The application combines Generative AI, Retrieval-Augmented Generation (RAG), vector embeddings, and document processing to create an interactive learning experience.

## ✨ Key Features

### 📄 PDF Document Processing
- Upload PDF study materials.
- Extract text while preserving page numbers.
- Split extracted content into smaller overlapping chunks.
- Generate vector embeddings for semantic retrieval.

### 💬 AI-Powered Document Q&A
- Ask questions based on uploaded documents.
- Retrieve relevant document chunks using ChromaDB.
- Generate contextual answers using Google Gemini.
- Display source page references for grounded answers.
- Provide a fallback response when information is unavailable in the uploaded notes.

### 📝 AI Summary Generator
- Generate concise summaries of uploaded documents.
- Make lengthy study materials easier to revise.

### 🧠 AI Quiz Generator
- Generate multiple-choice questions from uploaded documents.
- Submit answers and calculate quiz scores.
- Review incorrect answers with explanations.

### 📊 Learning Progress Dashboard
- Track quiz attempts.
- Monitor average quiz performance.
- Identify weak topics.
- Maintain quiz history using SQLite.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Generative AI | Google Gemini |
| Document Processing | PyMuPDF |
| Text Splitting | LangChain Text Splitters |
| Embeddings | Sentence Transformers |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| RAG Framework | LangChain |
| Database | SQLite |
| Environment Management | Python-dotenv |
| Deployment | Streamlit Community Cloud |

## 🏗️ System Architecture

The application follows a document-based Retrieval-Augmented Generation workflow.

1. **PDF Upload:** The user uploads a study document.
2. **Text Extraction:** PyMuPDF extracts text and page information.
3. **Chunking:** LangChain splits the extracted text into smaller chunks while preserving page metadata.
4. **Embedding Generation:** Sentence Transformers converts chunks into vector embeddings.
5. **Vector Storage:** ChromaDB stores the embeddings for similarity-based retrieval.
6. **Question Answering:** Relevant chunks are retrieved and passed to Google Gemini.
7. **Response Generation:** Gemini generates document-grounded answers with source page references.

Additional modules support document summarization, quiz generation, and learning progress tracking.

## 📂 Project Structure

```text
ai-studymate/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── src/
│   ├── pdf_processor.py
│   ├── text_splitter.py
│   ├── vector_store.py
│   ├── rag_pipeline.py
│   ├── summarizer.py
│   ├── quiz_generator.py
│   └── progress_tracker.py
│
└── data/
    ├── chroma_db/
    └── studymate_progress.db
```

*Local database files are excluded from GitHub through `.gitignore`.*

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/afra007fa/ai-studymate.git
cd ai-studymate
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never upload API keys or other sensitive credentials to GitHub.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔐 Security

- API credentials are stored using environment variables.
- `.env` files are excluded from version control.
- Local vector database and progress database files are excluded from GitHub.

## 🚀 Live Deployment

Experience AI StudyMate here:

**[🌙 Launch AI StudyMate](https://ai-studymate-afra.streamlit.app/)**

The application is deployed using Streamlit Community Cloud.

## 🎓 Project Information

**Project:** AI StudyMate – Document Q&A & Learning Companion

**Internship:** DevNest Generative AI Internship

**Duration:** 30 Days

**Author:** Fathima Afra M J

## 💡 Future Enhancements

- Support for additional document formats.
- Improved personalized learning recommendations.
- Advanced analytics and topic-wise performance insights.
- Enhanced document comparison and learning tools.

---

<p align="center">
  <b>Built with 💜 using Generative AI</b>
  <br>
  Making learning smarter, simpler, and more interactive.
</p>