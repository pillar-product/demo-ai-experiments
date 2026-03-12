"""RAG chatbot prototype using LangChain + ChromaDB."""

from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain.prompts import ChatPromptTemplate
from langchain.schema.runnable import RunnablePassthrough
from langchain_community.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter

# System prompt for the RAG assistant
SYSTEM_PROMPT = """You are an internal knowledge assistant for the investment research team.
Answer questions based ONLY on the provided context from our internal documents.
If the context doesn't contain enough information, say so clearly.
Always cite the source document when referencing specific data points.
Never fabricate statistics or make claims not supported by the context.

Context: {context}

Question: {question}"""

def create_vectorstore(documents: list[str]) -> Chroma:
    """Create a ChromaDB vector store from documents."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    chunks = splitter.create_documents(documents)
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    return Chroma.from_documents(chunks, embeddings)


def create_rag_chain(vectorstore: Chroma):
    """Create a RAG chain with retrieval + LLM."""
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    llm = ChatOpenAI(model="gpt-4o", temperature=0)
    prompt = ChatPromptTemplate.from_template(SYSTEM_PROMPT)

    chain = (
        {"context": retriever, "question": RunnablePassthrough()}
        | prompt
        | llm
    )
    return chain


if __name__ == "__main__":
    sample_docs = [
        "Q3 2024 portfolio returns were 8.2% net of fees, outperforming the benchmark by 120bps.",
        "The real estate allocation was reduced from 15% to 12% due to rising interest rates.",
        "Infrastructure investments in renewable energy generated a 14% IRR over the last 3 years.",
    ]
    store = create_vectorstore(sample_docs)
    chain = create_rag_chain(store)
    answer = chain.invoke("What were the Q3 returns?")
    print(answer.content)
