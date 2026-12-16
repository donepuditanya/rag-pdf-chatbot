# Chat with your PDFs (RAG)
Live demo:https://rag-pdf-chatbot-9xne7293ehmmdwmn6hbrhz.streamlit.app/
![Demo](Screenshot%202026-12-16%20140449.png)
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
