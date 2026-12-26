# Chat with your PDFs (RAG)

> **Now available as an AI agent skill:** [PDF QA Citations on Agensi](https://www.agensi.io/skills/pdf-qa-citations). A lightweight, fully local version of this project that lets agents like Claude Code, Codex and Cursor answer questions from your PDFs with page-level citations.

Live demo: https://rag-pdf-chatbot-9xne7293ehmmdwmn6hbrhz.streamlit.app/

![Demo](demo.png)

Ask questions about your PDF notes and get answers with page-level sources.

## How it works
PDF -> text chunks -> embeddings (HuggingFace) -> FAISS search -> Groq LLM answer

## Tech stack
Python, LangChain, FAISS, sentence-transformers, Groq API, Streamlit

## Run locally
1. py -3.11 -m venv venv
2. venv\Scripts\activate
3. pip install -r requirements.txt
4. Create a .env file with GROQ_API_KEY=your_key
5. streamlit run app.py
