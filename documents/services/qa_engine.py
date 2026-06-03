from langchain_ollama import OllamaLLM

from .vector_store import get_vector_db


llm = OllamaLLM(
    model="gemma3:4b"
)


def ask_question(question):

    vector_db = get_vector_db()

    docs = vector_db.similarity_search(
        question,
        k=5
    )

    sources = []

    for doc in docs:

        name = doc.metadata.get(
            "document_name",
            "Unknown"
        )

        sources.append(name)

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    prompt = f"""
    Answer only using the provided context.

    If the answer is not present in the context,
    say "I could not find the answer in the uploaded documents."

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    response = llm.invoke(prompt)

    return {
        "answer": response,
        "sources": list(set(sources))
    }