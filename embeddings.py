from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings

from src.config import CHROMA_DIR, EMBEDDING_MODEL


def get_embeddings(api_key: str) -> GoogleGenerativeAIEmbeddings:
    """Return a Google Generative AI embeddings instance."""
    return GoogleGenerativeAIEmbeddings(
        model=EMBEDDING_MODEL,
        google_api_key=api_key,
    )


def create_vector_store(documents: list, api_key: str) -> Chroma:
    """Create or overwrite the Chroma vector store from document chunks."""
    CHROMA_DIR.mkdir(parents=True, exist_ok=True)

    embeddings = get_embeddings(api_key)

    vector_store = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        persist_directory=str(CHROMA_DIR),
    )

    return vector_store
