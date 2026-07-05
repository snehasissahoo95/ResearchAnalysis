from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings, ChatOllama

# Embedding model (same one used during ingestion)
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# Load existing Chroma database
vector_db = Chroma(
    persist_directory="./chroma_db",
    embedding_function=embeddings
)

# LLM
llm = ChatOllama(
    model="qwen2.5-coder",
    temperature=0.3
)

print("RAG Chatbot")
print("Type 'exit' to quit.\n")

while True:

    question = input("You: ")

    if question.lower() == "exit":
        break

    # Retrieve top 3 chunks
    docs = vector_db.similarity_search(
        question,
        k=3
    )

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    prompt = f"""
You are a helpful assistant.

Answer ONLY using the provided context.

If the answer is not present in the context, reply:

"I don't know based on the provided document."

Context:
{context}

Question:
{question}
"""

    response = llm.invoke(prompt)

    print("\nAssistant:")
    print(response.content)
    print("-" * 60)