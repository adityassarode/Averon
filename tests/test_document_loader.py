from pipelines.document_loader import load_document

def test_load_document():
    print(load_document("Averon/plan.md"))
    print(load_document("Averon/nonexistent_file.txt")) # Returns an error message

test_load_document()