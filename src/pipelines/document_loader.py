from langchain_unstructured import UnstructuredLoader
from langchain_core.documents import Document

def load_document(file_path: str) -> str:
    try:
        loader = UnstructuredLoader([file_path])
        docs = loader.load()
        content = ""
        
        for doc in docs:
            page_content = doc.page_content.strip()
            content += page_content
        return [Document(metadata={"source": file_path}, page_content=content)]
    except Exception as e:
        return f"Error loading document: {e}"
