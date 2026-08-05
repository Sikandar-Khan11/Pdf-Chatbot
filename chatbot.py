from langchain_chroma import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI

from src.config import CHROMA_DIR, LLM_MODEL, SIMILARITY_K
from src.embeddings import get_embeddings


def ask_question(question: str, api_key: str) -> str:
    """Answer a question using retrieved PDF context and Gemini."""
    embeddings = get_embeddings(api_key)

    db = Chroma(
        persist_directory=str(CHROMA_DIR),
        embedding_function=embeddings,
    )

    docs = db.similarity_search(question, k=SIMILARITY_K)
    context = "\n".join(doc.page_content for doc in docs)

    prompt = f"""Answer using only the PDF information below.
If the answer is not in the context, say you cannot find it in the PDF.

Context:
{context}

Question:
{question}
"""

    llm = ChatGoogleGenerativeAI(
        model=LLM_MODEL,
        google_api_key=api_key,
        temperature=0.3,
    )

    response = llm.invoke(prompt)
    return response.content
