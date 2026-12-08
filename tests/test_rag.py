from averon.tools.rag import rag
from rich import print

def test_rag():
    # Test the RAG function with a sample query
    query = "What is the purpose of Averon?"
    result = rag(query)
    print(result)  # Should return a relevant answer based on the documents in the vector store
    

test_rag()