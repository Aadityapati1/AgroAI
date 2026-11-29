
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from rag.retriever import search_documents

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(timeout=30000)
)



def ask_agroai(question):

    print("Step 1: Searching agricultural documents...", flush=True)

    documents = search_documents(question)

    print("Step 2: Documents retrieved successfully!", flush=True)

    context = "\n\n".join(
        document.page_content for document in documents
    )

    print("Step 3: Sending question to Gemini...", flush=True)

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"""
Answer the question using only the following context.
If the answer is not available, say so.

Context:
{context}

Question:
{question}
"""
    )

    print("Step 4: Gemini response received!", flush=True)

    return response.text

    context = "\n\n".join(
        document.page_content for document in documents
    )

    prompt = f"""
You are AgroAI, an agricultural assistant.

Answer the user's question using ONLY the context below.

If the context does not contain enough information,
clearly say that the document does not provide
sufficient information.

Do not invent facts.

Context:
{context}

User Question:
{question}

Provide a clear and easy-to-understand answer.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text


if __name__ == "__main__":

    question = "What are the requirements of Bharat GAP certification?"

    answer = ask_agroai(question)

    print("\nAgroAI Answer")
    print("----------------------")
    print(answer)
