from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings


def load_vector_db():

    embeddings = OllamaEmbeddings(
        model="nomic-embed-text"
    )

    print("Loading Vector Database...")

    return Chroma(
        persist_directory="vector_db",
        embedding_function=embeddings
    )