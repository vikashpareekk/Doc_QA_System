from langchain_chroma import Chroma

from .embedding import embeddings


VECTOR_DB_PATH = "chroma_db"


def get_vector_db():

    return Chroma(
        persist_directory=VECTOR_DB_PATH,
        embedding_function=embeddings
    )