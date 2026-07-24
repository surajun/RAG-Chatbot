from os.path import basename

from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama


llm = ChatOllama(
    model="llama3.2:3b"
)


def get_answer(vector_db, question, mode):

    # ===========================
    # AI ONLY
    # ===========================

    if mode == "AI Only":

        response = llm.invoke(question)

        return {
            "answer": response.content,
            "sources": []
        }

    # ===========================
    # Similarity Search
    # ===========================

    results = vector_db.similarity_search_with_score(
        question,
        k=3
    )

    docs = []

    scores = []

    for doc, score in results:

        docs.append(doc)

        scores.append(score)

    # ===========================
    # AUTO MODE
    # ===========================

    if mode == "Auto":

        if len(scores) == 0:

            response = llm.invoke(question)

            return {
                "answer": response.content,
                "sources": []
            }

        best_score = min(scores)

        print(f"Similarity Score: {best_score}")

        # Lower score = Better match
        # Threshold may need tuning
        if best_score > 0.7:

            response = llm.invoke(question)

            return {
                "answer": response.content,
                "sources": []
            }

    # ===========================
    # Build Context
    # ===========================

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    prompt = ChatPromptTemplate.from_template(
"""
You are an expert assistant.

Answer ONLY from the provided context.

If the answer is not available in the context, say:

"I couldn't find this information in the uploaded documents."

Context:
{context}

Question:
{question}
"""
    )

    final_prompt = prompt.invoke(
        {
            "context": context,
            "question": question
        }
    )

    response = llm.invoke(final_prompt)

    sources = []

    for doc in docs:

        filename = basename(
            doc.metadata.get("source", "Unknown")
        )

        page = doc.metadata.get("page", 0) + 1

        source = f"{filename} (Page {page})"

        if source not in sources:

            sources.append(source)

    return {
        "answer": response.content,
        "sources": sources
    }