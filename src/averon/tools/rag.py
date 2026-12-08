from averon.config import embedding_model
from averon.database.db import vectorstore
from langchain_chroma import Chroma
import re

def rag(query: str) -> str:
    """
    Perform a retrieval-augmented generation (RAG) operation.

    Args:
        query (str): The query to perform RAG on.

    Returns:
        str: The generated response based on the query and retrieved documents.
    """
    
    retriver = vectorstore.as_retriever(search_type="mmr", search_kwargs={"k": 3, "fetch_k": 5, "lambda_mult": 0.5})
    response = retriver.invoke(query)
    content = "\n\n".join([doc.page_content for doc in response])
    
    return content.strip()