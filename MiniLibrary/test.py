from operation import *

# Helper to reset data between tests
def clear_data():
    books.clear()
    members.clear()


# ----- TESTS -----
def test_add_book():
    clear_data()
    result = add_book("123", "Python 101", "John Doe", "Non-Fiction", 3)
    assert result == True, "Failed to add book"
    assert "123" in books, "Book missing in catalog"
    print("✓ Test add_book passed")


def test_add_member():
    clear_data()
    result = add_member("M01", "Alice", "alice@email.com")
    assert result == True, "Failed to add member"
    assert members[0]["borrowed_books"] == [], "Should start empty"
    print("✓ Test add_member passed")


def test_borrow_and_return():
    clear_data()
    add_book("123", "Python 101", "John Doe", "Non-Fiction", 2)
    add_member("M01", "Alice", "alice@email.com")

    # Borrow
    result = borrow_book("123", "M01")
    assert result == True, "Failed to borrow"
    assert books["123"]["total_copies"] == 1, "Copies not updated"
    assert "123" in members[0]["borrowed_books"], "Book missing from member"

    # Return
    result = return_book("123", "M01")
    assert result == True, "Failed to return"
    assert books["123"]["total_copies"] == 2, "Copies not restored"
    assert "123" not in members[0]["borrowed_books"], "Book not removed"
    print("✓ Test borrow_and_return passed")


def test_update_book_and_member():
    clear_data()
    add_book("123", "Old Title", "Author A", "Fiction", 1)
    add_member("M01", "Alice", "alice@email.com")

    update_book("123", title="New Title", total_copies=5)
    update_member("M01", email="alice.new@email.com")

    assert books["123"]["title"] == "New Title", "Book title not updated"
    assert members[0]["email"] == "alice.new@email.com", "Member email not updated"
    print("✓ Test update_book_and_member passed")


def test_delete_operations():
    clear_data()
    add_book("123", "Python", "Author", "Fiction", 1)
    add_member("M01", "Alice", "alice@email.com")

    # Borrow and try delete
    borrow_book("123", "M01")
    assert delete_book("123") == False, "Should not delete borrowed book"
    assert delete_member("M01") == False, "Should not delete member with book"

    # Return and delete
    return_book("123", "M01")
    assert delete_book("123") == True, "Should delete book now"
    assert delete_member("M01") == True, "Should delete member now"
    print("✓ Test delete_operations passed")


# Run all tests
if __name__ == "__main__":
    print("\nRunning all tests...")
    test_add_book()
    test_add_member()
    test_borrow_and_return()
    test_update_book_and_member()
    test_delete_operations()
    print("All tests passed ")