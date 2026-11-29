from pathlib import Path

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Existing ChromaDB location
DB_DIR = BASE_DIR / "data" / "chroma_db"


def get_retriever():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = Chroma(
        collection_name="agroai_knowledge",
        embedding_function=embeddings,
        persist_directory=str(DB_DIR)
    )

    return vector_store.as_retriever(
        search_kwargs={"k": 3}
    )


def search_documents(question):

    retriever = get_retriever()

    results = retriever.invoke(question)

    return results


if __name__ == "__main__":

    question = "What are the requirements of Bharat GAP certification?"

    results = search_documents(question)

    print("\nAgroAI Document Search")
    print("----------------------")

    for i, document in enumerate(results, start=1):

        print(f"\nResult {i}:")
        print(document.page_content[:700])

        print("Source:", document.metadata)
