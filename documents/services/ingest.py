import uuid

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

from .document_loader import extract_text
from .vector_store import get_vector_db


def process_document(file_path):

    text = extract_text(file_path)

    if not text:
        return

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_text(text)

    vector_db = get_vector_db()

    ids = [
        str(uuid.uuid4())
        for _ in chunks
    ]

    metadatas = []

    for _ in chunks:
        metadatas.append(
            {
                "document_name": file_path
            }
        )

    vector_db.add_texts(
        texts=chunks,
        metadatas=metadatas,
        ids=ids
    )

    print(
        f"{len(chunks)} chunks stored."
    )