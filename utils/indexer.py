from os.path import basename

from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_ollama import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter


def index_pdf(file_path):

    # ==========================
    # Load PDF
    # ==========================

    loader = PyPDFLoader(file_path)

    docs = loader.load()

    filename = basename(file_path)

    # ==========================
    # Add Metadata
    # ==========================

    for doc in docs:

        doc.metadata["document"] = filename

    # ==========================
    # Split into Chunks
    # ==========================

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(docs)

    # ==========================
    # Embedding Model
    # ==========================

    embeddings = OllamaEmbeddings(
        model="nomic-embed-text"
    )

    vector_db = Chroma(
        persist_directory="vector_db",
        embedding_function=embeddings
    )

    # ==========================
    # Create Stable Chunk IDs
    # ==========================

    ids = []

    for index in range(len(chunks)):

        ids.append(
            f"{filename}_{index}"
        )

    # ==========================
    # Store in Chroma
    # ==========================

    vector_db.add_documents(
        documents=chunks,
        ids=ids
    )