# AI StudyMate

AI-powered web app that helps students learn from their own study PDFs.
Upload a PDF, ask questions, get answers with file name and page number,
then practise with summaries, quizzes and flashcards and track weak topics.

**Status:** Planning phase (First Review). Development in progress.

## Features
- PDF upload and page-wise text extraction
- Document Q&A with source citations
- Simple explanations, summaries and revision notes
- MCQs, short-answer questions and flashcards
- Quiz score tracking and weak-topic detection
- Grounded answers: says so when the answer is not in the documents

## Tech stack
Python, Streamlit, PyMuPDF, Sentence Transformers, ChromaDB, Claude API, SQLite

## Architecture
```mermaid
flowchart TD
    A[User Interface - Streamlit] --> B[PDF Extraction - PyMuPDF]
    B --> C[Text Chunking - with page numbers]
    C --> D[Embeddings - Sentence Transformers]
    D --> E[(Vector Database - ChromaDB)]
    A -->|question / topic| F[Retrieval - top matching chunks]
    E --> F
    F --> G[LLM - Claude API]
    G --> H[Q&A with citations]
    G --> I[Summaries and explanations]
    G --> J[Quizzes and flashcards]
    H --> K[(Progress Storage - SQLite)]
    I --> K
    J --> K
    K --> A
```

## Setup
```bash
git clone https://github.com/joyceblessy27/ai-studymate.git
cd ai-studymate
python -m venv venv
venv\Scripts\activate        # Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
```
Copy `.env.example` to `.env` and add your own API key.
Never commit `.env`.

## Run
```bash
streamlit run app.py
```
(coming soon)

## Docs
Planning report: [docs/](docs/)

## Author
Joyce Blessy, B.E. CSE, St. Joseph's Institute of Technology, Chennai
