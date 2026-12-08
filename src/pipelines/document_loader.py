from langchain_unstructured import UnstructuredLoader

def load_document(file_path: str) -> str:
    try:
        loader = UnstructuredLoader([file_path])
        docs = loader.load()
        content = ""
        for doc in docs:
            page_content = doc.page_content
            content += page_content
        return content
    except Exception as e:
        return f"Error loading document: {e}"