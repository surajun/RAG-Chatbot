from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="llama3.2:3b"
)

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an AI Assistant.

Rules:

1. Explain simply.
2. Give examples.
3. Use bullet points whenever possible.
4. If the question is programming related,
   provide code examples.
5. Be friendly.
"""
        ),

        (
            "human",
            "{question}"
        )
    ]
)

chain = prompt | llm

response = chain.invoke(
    {
        "question":"Explain JVM"
    }
)

print(response.content)