from averon.tools.vectorstore_manager import vectorstore_manager

def test_vectorstore_manager():
    # Test adding a document
    add_result = vectorstore_manager(["plan.md", "test.md"], "add")
    print(add_result)  # Should indicate successful addition

    # Test deleting a document
    delete_result = vectorstore_manager(["plan.md", "test.md"], "delete")
    print(delete_result)  # Should indicate successful deletion

test_vectorstore_manager()