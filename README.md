# 📚 Local RAG Chatbot using Ollama, LangChain & ChromaDB

## 📌 Overview

The **Local RAG (Retrieval-Augmented Generation) Chatbot** is an AI-powered application that allows users to upload PDF documents and ask questions about their content. The chatbot retrieves the most relevant information from the uploaded documents using semantic search and generates accurate answers using a locally running Large Language Model (LLM).

Unlike cloud-based AI assistants, this project runs **entirely on the local machine**, ensuring data privacy and eliminating API costs.

---

# 🚀 Features

* 📄 Upload one or multiple PDF documents
* 🧠 Local LLM using Ollama (Llama 3.2)
* 🔍 Semantic search using embeddings
* 📚 ChromaDB vector database
* ✂️ Automatic document chunking
* 🏷 Metadata-based document management
* 🤖 Three chat modes:

  * Auto Mode
  * PDF Only Mode
  * AI Only Mode
* 📖 Source citation with page numbers
* 💬 Chat history
* 🚫 Duplicate PDF detection
* 🗑 Delete PDFs without rebuilding the vector database
* 💻 Fully offline execution

---

# 🛠 Tech Stack

## Frontend

* Streamlit

## Backend

* Python

## AI / LLM

* Ollama
* Llama 3.2

## Framework

* LangChain

## Vector Database

* ChromaDB

## Embedding Model

* nomic-embed-text

## PDF Processing

* PyPDFLoader

---

# 📂 Project Structure

```
Local-RAG-Chatbot/

│
├── app.py
│
├── documents/
│
├── vector_db/
│
├── utils/
│   ├── loader.py
│   ├── pdf_manager.py
│   ├── indexer.py
│   ├── knowledge_base.py
│   ├── rag_chain.py
│
├── requirements.txt
│
└── README.md
```

---

# ⚙️ System Architecture

```
                   Upload PDF
                        │
                        ▼
              Save PDF to documents/
                        │
                        ▼
                Load PDF Pages
                        │
                        ▼
               Split into Chunks
                        │
                        ▼
          Generate Vector Embeddings
                        │
                        ▼
          Store in Chroma Vector DB
                        │
                        ▼
────────────────────────────────────────

                  User Question
                        │
                        ▼
                 Chat Mode Selected
             ┌─────────┼─────────┐
             ▼         ▼         ▼
        PDF Only    AI Only     Auto
             │         │         │
             ▼         ▼         ▼
        Semantic     Ollama   Similarity Search
         Search                 │
                                ▼
                      PDF Match Found?
                        │
                 ┌──────┴──────┐
                 ▼             ▼
            Use PDF       Use AI Model
                 │             │
                 └──────┬──────┘
                        ▼
                  Generate Answer
                        │
                        ▼
               Display Sources
```

---

# 🧠 How the Project Works

## Step 1: Upload PDF

The user uploads one or more PDF documents.

---

## Step 2: PDF Processing

The uploaded document is loaded using **PyPDFLoader**.

Each page is extracted as text.

---

## Step 3: Chunking

Large documents are divided into smaller chunks using **RecursiveCharacterTextSplitter**.

Configuration:

* Chunk Size: 500
* Chunk Overlap: 50

Chunking improves retrieval accuracy.

---

## Step 4: Embedding Generation

Each chunk is converted into a numerical vector using the **nomic-embed-text** embedding model.

These vectors capture the semantic meaning of the text.

---

## Step 5: Store in ChromaDB

The embeddings are stored in ChromaDB along with metadata.

Example metadata:

```
Document:
OperatingSystem.pdf

Page:
3

Source:
documents/OperatingSystem.pdf
```

---

## Step 6: User Query

The user asks a question.

Example:

> What is a Process?

---

## Step 7: Semantic Search

Instead of keyword matching, ChromaDB performs similarity search.

The most relevant chunks are retrieved.

---

## Step 8: Prompt Construction

Retrieved chunks are combined into a prompt.

Example:

```
Context:
...

Question:
...
```

---

## Step 9: LLM Response

The prompt is passed to the Ollama model.

The model generates a context-aware answer.

---

## Step 10: Source Citation

The chatbot displays the answer along with the source PDF name and page number.

Example:

```
OperatingSystem.pdf
(Page 12)
```

---

# 💬 Chat Modes

## 📄 PDF Only

Answers are generated only from uploaded documents.

If the information is unavailable, the chatbot responds that it could not find the answer in the uploaded documents.

---

## 🤖 AI Only

The chatbot ignores uploaded PDFs.

The response is generated entirely from the local LLM's knowledge.

---

## 🔀 Auto

The chatbot first searches the uploaded PDFs.

If relevant content is found, it answers using the documents.

Otherwise, it falls back to the LLM's general knowledge.

---

# 🗑 PDF Deletion

Each chunk stores metadata identifying the original document.

Example:

```
document = OperatingSystem.pdf
```

When a PDF is deleted:

1. The PDF file is removed.
2. The corresponding vectors are removed from ChromaDB using metadata.
3. Remaining documents stay intact.

This avoids rebuilding the entire vector database and improves performance.

---

# 📖 Source Attribution

Each response displays:

* PDF Name
* Page Number

This improves transparency and allows users to verify answers.

---

# ▶️ Installation

## Clone the Repository

```bash
git clone https://github.com/your-username/local-rag-chatbot.git
```

```
cd local-rag-chatbot
```

---

## Create Virtual Environment

Windows:

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Install Ollama

Download and install Ollama.

Pull the required models:

```bash
ollama pull llama3.2:3b
```

```bash
ollama pull nomic-embed-text
```

---

## Run the Application

```bash
streamlit run app.py
```

---

# 📷 Screenshots

Add screenshots of:

* Home Page
* Upload PDF
* Chat Interface
* Source Citation
* Auto Mode
* AI Only Mode
* PDF Only Mode

---

# Challenges Faced

* Designing an efficient Retrieval-Augmented Generation pipeline.
* Managing multiple PDFs.
* Preventing duplicate uploads.
* Implementing semantic search using embeddings.
* Handling document deletion without rebuilding the vector database.
* Separating AI responses from document-based responses using multiple chat modes.
* Organizing the project into reusable modules.

---

# Future Enhancements

* Streaming responses
* Conversation memory
* Support for Word, TXT and Markdown files
* Web search integration for real-time information
* Authentication
* Docker deployment
* REST API version
* Model selection (Llama, Mistral, Gemma, etc.)

---

# Learning Outcomes

Through this project, I gained practical experience with:

* Retrieval-Augmented Generation (RAG)
* LangChain
* Ollama
* ChromaDB
* Embedding models
* Semantic Search
* Prompt Engineering
* Vector Databases
* Streamlit
* PDF Parsing
* Metadata Management
* Project Architecture
* AI Application Development

---

# Conclusion

This project demonstrates the implementation of a complete **offline Retrieval-Augmented Generation (RAG) system** using modern open-source AI technologies. It combines semantic search, vector databases, and local language models to provide context-aware answers from uploaded documents while preserving user privacy.

The modular architecture makes the application scalable, maintainable, and easy to extend with future capabilities such as web search, memory, additional document formats, and REST APIs.
