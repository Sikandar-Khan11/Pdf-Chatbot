import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

from src.chatbot import ask_question
from src.config import UPLOADS_DIR
from src.embeddings import create_vector_store
from src.pdf_loader import load_pdf
from src.text_splitter import split_text

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

st.set_page_config(page_title="PDF Chatbot", page_icon="📚")

st.title("📚 PDF Chatbot")
st.write("Upload a PDF and ask questions about its content.")

if not API_KEY:
    st.error(
        "Missing `GOOGLE_API_KEY`. Copy `.env.example` to `.env` and add your key."
    )
    st.stop()

pdf = st.file_uploader("Upload PDF", type="pdf")

if pdf:
    UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
    path = UPLOADS_DIR / pdf.name

    if st.session_state.get("last_pdf") != pdf.name:
        st.session_state["pdf_processed"] = False
        st.session_state["last_pdf"] = pdf.name

    with open(path, "wb") as f:
        f.write(pdf.getbuffer())

    st.success(f"Uploaded: {pdf.name}")

    if st.button("Process PDF"):
        with st.spinner("Reading and indexing PDF..."):
            documents = load_pdf(str(path))
            chunks = split_text(documents)
            create_vector_store(chunks, API_KEY)
            st.session_state["pdf_processed"] = True
        st.success(f"Processed {len(chunks)} text chunks.")

    if st.session_state.get("pdf_processed"):
        question = st.text_input("Ask a question about the PDF")

        if question:
            with st.spinner("Thinking..."):
                answer = ask_question(question, API_KEY)
            st.write("### Answer")
            st.write(answer)
    else:
        st.info("Click **Process PDF** before asking questions.")
