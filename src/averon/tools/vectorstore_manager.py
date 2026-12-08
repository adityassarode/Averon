from langchain_chroma import Chroma
from averon.database.db import vectorstore
from averon.config import embedding_model
from averon.pipelines.document_loader import load_document
from averon.pipelines.text_splitters import split_documents




def vectorstore_manager(file_paths: list, operation: str):
    """
    Add a document to the vector store.

    Args:
        file_path (str): Path to the document to add.
        metadata (dict): Metadata to associate with every chunk.
            Expected fields:
                document_id (str): Unique identifier for the document.
                source (str): Original document path.
                project_id (str): Identifier of the project the document belongs to.
    """
    if operation.lower() == "add":
        try:
            
            documents = load_document(file_paths)
            chunks = split_documents(documents)
            vectorstore.add_documents(documents=chunks)
            return f"Successfully added {len(chunks)} chunks to the vector store."
        except Exception as e:
            return f"Error adding document to vector store: {e}"
    elif operation.lower() == "delete":
        try:
            for file_path in file_paths:
                vectorstore.delete(where={"source": file_path})
            return f"Successfully deleted documents from the vector store."
        except Exception as e:
            return f"Error deleting document from vector store: {e}"
    else:
        return "Invalid operation. Please specify 'add' or 'delete'."
