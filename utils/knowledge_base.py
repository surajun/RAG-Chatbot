import os

from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

from utils.loader import load_vector_db
from utils.pdf_manager import save_uploaded_pdf
from utils.indexer import index_pdf


def upload_and_index(uploaded_file):

    file_path = os.path.join(
        "documents",
        uploaded_file.name
    )

    # Prevent duplicate uploads
    if os.path.exists(file_path):

        return False

    # Save PDF
    file_path = save_uploaded_pdf(uploaded_file)

    # Index PDF
    index_pdf(file_path)

    return True


def delete_pdf(filename):

    # ==========================
    # Delete PDF File
    # ==========================

    file_path = os.path.join(
        "documents",
        filename
    )

    if not os.path.exists(file_path):

        return False

    os.remove(file_path)

    # ==========================
    # Delete Embeddings
    # ==========================

    embeddings = OllamaEmbeddings(
        model="nomic-embed-text"
    )

    vector_db = Chroma(
        persist_directory="vector_db",
        embedding_function=embeddings
    )

    vector_db.delete(
        where={
            "document": filename
        }
    )

    print(f"Deleted vectors for {filename}")

    return True


def get_vector_db():

    return load_vector_db()