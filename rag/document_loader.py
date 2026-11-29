
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Data folder
DATA_DIR = BASE_DIR / "data"


def load_documents():

    documents = []

    pdf_files = list(DATA_DIR.glob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError(
            f"No PDF documents found in {DATA_DIR}"
        )

    for pdf_file in pdf_files:

        print(f"Loading: {pdf_file.name}")

        loader = PyPDFLoader(str(pdf_file))
        pages = loader.load()

        documents.extend(pages)

        print(f"Loaded {len(pages)} pages")

    print(f"\nTotal pages loaded: {len(documents)}")

    return documents


if __name__ == "__main__":

    docs = load_documents()

    print("\nFirst page preview:")
    print(docs[0].page_content[:1000])
