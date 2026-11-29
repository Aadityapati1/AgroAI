
from pathlib import Path
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from rag.document_loader import load_documents
from rag.text_splitter import split_documents

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Vector database location
DB_DIR = BASE_DIR / "data" / "chroma_db"


def create_vector_store():

    print("Loading embedding model...")

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    print("Loading agricultural documents...")
    documents = load_documents()

    print("Splitting documents...")
    chunks = split_documents(documents)

    print("Creating ChromaDB vector store...")

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name="agroai_knowledge",
        persist_directory=str(DB_DIR)
    )

    print("\nVector database created successfully!")
    print("Total chunks stored:", len(chunks))

    return vector_store


if __name__ == "__main__":
    create_vector_store()