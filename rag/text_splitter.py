
from langchain_text_splitters import RecursiveCharacterTextSplitter
from rag.document_loader import load_documents


def split_documents(documents):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", ".", " ", ""]
    )

    chunks = text_splitter.split_documents(documents)

    print("Document splitting completed!")
    print("Total document pages:", len(documents))
    print("Total text chunks:", len(chunks))

    return chunks


if __name__ == "__main__":

    documents = load_documents()

    chunks = split_documents(documents)

    print("\nFirst chunk preview:")
    print(chunks[0].page_content[:500])

    print("\nChunk metadata:")
    print(chunks[0].metadata)
