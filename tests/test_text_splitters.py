from pipelines.document_loader import load_document
from pipelines.text_splitters import split_documents
from rich import print
def test_text_splitter():
    docs = load_document("/home/adityassarode/Documents/Agentic AI/Averon/plan.md")
    chunks = split_documents(docs)
    print(len(chunks))
    print(chunks)
    print(chunks[0].page_content)

test_text_splitter()