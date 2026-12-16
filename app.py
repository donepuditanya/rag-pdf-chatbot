import tempfile
import streamlit as st
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq

load_dotenv()
st.set_page_config(page_title="Chat with your PDFs", page_icon="📄")
st.title("📄 Chat with your PDFs")

@st.cache_resource
def get_embeddings():
    return HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

llm = ChatGroq(model="openai/gpt-oss-120b", max_tokens=1000)

files = st.file_uploader("Upload PDFs", type="pdf", accept_multiple_files=True)

if files and st.button("Process PDFs"):
    docs = []
    for f in files:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(f.read())
        docs += PyPDFLoader(tmp.name).load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
    chunks = splitter.split_documents(docs)
    st.session_state.db = FAISS.from_documents(chunks, get_embeddings())
    st.success(f"Processed {len(chunks)} chunks")

question = st.text_input("Ask a question about your PDFs")

if question and "db" in st.session_state:
    results = st.session_state.db.similarity_search(question, k=4)
    context = "\n\n".join(r.page_content for r in results)
    prompt = (
        "Answer only using the context below. "
        "If the answer isn't there, say you don't know.\n\n"
        f"Context:\n{context}\n\nQuestion: {question}"
    )
    st.write(llm.invoke(prompt).content)
    with st.expander("Sources"):
        for r in results:
            st.caption(f"Page {r.metadata.get('page', 0) + 1}")
            st.write(r.page_content[:300] + "...")
elif question:
    st.warning("Upload and process a PDF first.")