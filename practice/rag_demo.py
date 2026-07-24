from langchain_chroma import Chroma
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_core.prompts import ChatPromptTemplate

# Load embedding model
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# Load vector database
vector_db = Chroma(
    persist_directory="vector_db",
    embedding_function=embeddings
)

# Create retriever
retriever = vector_db.as_retriever(
    search_kwargs={"k": 3}
)

# Load LLM
llm = ChatOllama(
    model="llama3.2:3b"
)

# Prompt Template
prompt = ChatPromptTemplate.from_template("""
You are a helpful DBMS assistant.

Answer ONLY from the given context.

Context:
{context}

Question:
{question}
""")

# User Question
question = "What is Normalization?"

# Retrieve relevant chunks
docs = retriever.invoke(question)

# Combine chunks into one string
context = "\n\n".join(doc.page_content for doc in docs)

# Create final prompt
final_prompt = prompt.invoke({
    "context": context,
    "question": question
})

# Generate answer
response = llm.invoke(final_prompt)

print(response.content)