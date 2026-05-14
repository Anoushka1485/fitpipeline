from langchain_ollama import ChatOllama
from langchain_postgres import PGVector
from langchain.prompts import ChatPromptTemplate
from langchain.schema.runnable import RunnablePassthrough
from langchain.schema.output_parser import StrOutputParser
from ai.embeddings import get_embeddings
from app.core.config import settings

PROMPT_TEMPLATE = """You are FitPipeline AI, a personal fitness analyst.
Use the following workout history context to answer the user's question.
Be specific — reference actual exercises, volumes, and dates from the context.
If you can't answer from the context, say so clearly.

Context:
{context}

Question: {question}
"""


def get_vectorstore():
    return PGVector(
        embeddings=get_embeddings(),
        collection_name="workout_embeddings",
        connection=settings.database_url,
    )


def build_rag_chain():
    vectorstore = get_vectorstore()
    retriever = vectorstore.as_retriever(search_kwargs={"k": 5})
    llm = ChatOllama(
        model=settings.ollama_model,
        base_url=settings.ollama_base_url,
        temperature=0.2,
    )
    prompt = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)

    chain = (
        {"context": retriever, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    return chain


def query(question: str) -> str:
    chain = build_rag_chain()
    return chain.invoke(question)
