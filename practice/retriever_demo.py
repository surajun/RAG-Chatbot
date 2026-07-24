from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

# Load embedding model
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# Load existing vector database
vector_db = Chroma(
    persist_directory="vector_db",
    embedding_function=embeddings
)

# Create retriever
retriever = vector_db.as_retriever(
    search_kwargs={"k": 3}
)

# Ask a question
query = "What is Normalization?"

results = retriever.invoke(query)

print("Retrieved Chunks:\n")

for i, doc in enumerate(results, start=1):
    print(f"\nChunk {i}")
    print("-" * 50)
    print(doc.page_content)