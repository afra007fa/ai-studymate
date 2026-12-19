# 📚 AI StudyMate – Document Q&A + Learning Companion

**An AI-powered learning companion that helps students understand documents, practise concepts, and improve their learning through personalized revision.**

## 👩‍💻 Project Information

- **Project:** AI StudyMate – Document Q&A + Learning Companion
- **Developer:** FATHIMA AFRA M J
- **Internship:** DevNest Generative AI Internship
- **Duration:** 30 Days
- **GitHub Repository:** https://github.com/afra007fa/ai-studymate
- **Project Planning Report:** [View PDF](AI_StudyMate_Revised_Project_Planning_Report.pdf)

## 🎯 Project Overview

AI StudyMate is a Generative AI-powered learning assistant designed to make studying more interactive and personalized.

Students will be able to upload PDF documents, ask questions about their study materials, generate learning resources, and track their progress.

The application will use Retrieval-Augmented Generation (RAG) to retrieve relevant information from uploaded documents before generating context-based responses.

## ✨ Planned Features

### 1. Document-Based Question Answering
- Upload PDF study materials.
- Ask questions based on uploaded documents.
- Retrieve relevant information using RAG.
- Generate context-based answers with source page references.

### 2. AI-Powered Learning Tools
- Generate document summaries.
- Simplify difficult concepts.
- Create multiple-choice questions (MCQs).
- Generate short-answer quizzes.
- Create flashcards for revision.

### 3. Personalized Learning
- Track quiz performance.
- Identify weak topics based on quiz results.
- Recommend topics for revision.
- Generate targeted practice questions.

### 4. Learning Dashboard
- View quiz scores and learning activity.
- Monitor learning progress.
- Access personalized revision recommendations.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application and user interface |
| PyMuPDF | PDF text extraction and page identification |
| LangChain | RAG pipeline orchestration |
| Sentence Transformers | Text embedding generation |
| ChromaDB | Vector database for semantic retrieval |
| Google Gemini API | AI-powered answers and learning content generation |
| SQLite | Learning activity and progress storage |
| Git & GitHub | Version control and project management |
| Pytest | Application testing |

## 🏗️ System Architecture

The application will follow this workflow:

**Document Processing**

PDF Upload → PyMuPDF → Text Chunking → Sentence Transformers → ChromaDB

**RAG-Based Question Answering**

Student Question → LangChain Retrieval Pipeline → Relevant Document Chunks → Gemini API → Context-Based Answer

**Personalized Learning**

Quiz Attempts → Performance Analysis → Weak Topic Identification → Revision Recommendations → Learning Dashboard

**Progress Storage**

Learning Activity and Quiz Results → SQLite

## 🔄 Development Approach

The project will be developed in the following stages:

1. Project setup and Streamlit interface.
2. PDF upload and text extraction.
3. Text chunking and embedding generation.
4. ChromaDB integration.
5. RAG pipeline development using LangChain.
6. Google Gemini API integration.
7. AI-powered learning tools.
8. Personalized progress tracking and dashboard.
9. Testing and deployment.

## 🚀 Expected Outcome

A functional AI-powered study companion that enables students to interact with their study materials, understand difficult concepts, practise through AI-generated quizzes, identify weak topics, and improve their learning through personalized revision recommendations.

## 📌 Project Status

**Currently in the planning and development preparation stage.**

More updates will be added as development progresses.

---

Developed by **FATHIMA AFRA M J** | DevNest Generative AI Internship
