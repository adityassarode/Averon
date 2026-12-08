from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_documents(docs):
    try:
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=70,
        )
        split_docs = text_splitter.split_documents(docs)
        return split_docs
    except Exception as e:
        return f"Error splitting documents: {e}"