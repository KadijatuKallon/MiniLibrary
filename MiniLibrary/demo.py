from operation import *

def print_line():
    """Prints a divider line."""
    print("\n" + "="*60)

def show_all_books():
    """Display all books in a nice format."""
    all_books = get_all_books()
    if not all_books:
        print("No books in the library yet.")
        return
    print("\n📚 BOOKS IN CATALOG:")
    print("-"*60)
    for isbn, info in all_books.items():
        print(f"ISBN: {isbn}")
        print(f"  Title: {info['title']}")
        print(f"  Author: {info['author']}")
        print(f"  Genre: {info['genre']}")
        print(f"  Available: {info['total_copies']} copies")
        print()

def show_all_members():
    """Display all members in a nice format."""
    all_members = get_all_members()
    if not all_members:
        print("No members registered yet.")
        return
    print("\n👥 REGISTERED MEMBERS:")
    print("-"*60)
    for member in all_members:
        print(f"ID: {member['member_id']}")
        print(f"  Name: {member['name']}")
        print(f"  Email: {member['email']}")
        borrowed = member['borrowed_books']
        if borrowed:
            print(f"  Borrowed: {', '.join(borrowed)}")
        else:
            print(f"  Borrowed: None")
        print()

def main_demo():
    """Run the main demonstration."""
    print_line()
    print("MINI LIBRARY MANAGEMENT SYSTEM - DEMO")
    print_line()

    print("\nAvailable genres:", ", ".join(GENRES))

    # PART 1: Add books
    print_line()
    print("PART 1: ADDING BOOKS TO THE LIBRARY")
    print_line()
    add_book("978-0-13-468599-1", "Clean Code", "Robert Martin", "Non-Fiction", 3)
    add_book("978-0-596-52068-7", "JavaScript: The Good Parts", "Douglas Crockford", "Non-Fiction", 2)
    add_book("978-0-7432-7356-5", "1984", "George Orwell", "Fiction", 4)
    add_book("978-0-345-39180-3", "Dune", "Frank Herbert", "Sci-Fi", 2)
    add_book("978-0-7434-3770-3", "The Da Vinci Code", "Dan Brown", "Thriller", 3)
    show_all_books()

    # PART 2: Add members
    print_line()
    print("PART 2: REGISTERING MEMBERS")
    print_line()
    add_member("M001", "Alice Johnson", "alice.j@email.com")
    add_member("M002", "Bob Williams", "bob.w@email.com")
    add_member("M003", "Carol Martinez", "carol.m@email.com")
    show_all_members()

    # PART 3: Search books
    print_line()
    print("PART 3: SEARCHING FOR BOOKS")
    print_line()
    print("\nSearching for books with 'code' in title...")
    results = search_books("code")
    for book in results:
        print(f"  Found: {book['title']} by {book['author']}")

    print("\nSearching for books by 'george'...")
    results = search_books("george", by="author")
    for book in results:
        print(f"  Found: {book['title']} by {book['author']}")

    # PART 4: Update records
    print_line()
    print("PART 4: UPDATING RECORDS")
    print_line()
    update_book("978-0-13-468599-1", total_copies=5)
    update_member("M001", email="alice.johnson@newemail.com")
    show_all_books()
    show_all_members()

    # PART 5: Borrow books
    print_line()
    print("PART 5: BORROWING BOOKS")
    print_line()
    borrow_book("978-0-7432-7356-5", "M001")
    borrow_book("978-0-345-39180-3", "M001")
    borrow_book("978-0-13-468599-1", "M002")
    show_all_books()
    show_all_members()

    # PART 6: Test unavailable book
    print_line()
    print("PART 6: TESTING UNAVAILABLE BOOKS")
    print_line()
    borrow_book("978-0-596-52068-7", "M003")
    if not borrow_book("978-0-596-52068-7", "M001"):
        print("✗ Cannot borrow - No copies available")

    # PART 7: Test 3-book limit
    print_line()
    print("PART 7: TESTING 3-BOOK LIMIT")
    print_line()
    if not borrow_book("978-0-7434-3770-3", "M001"):
        print("✗ Cannot borrow - 3 book limit reached")

    # PART 8: Return books
    print_line()
    print("PART 8: RETURNING BOOKS")
    print_line()
    return_book("978-0-7432-7356-5", "M001")
    return_book("978-0-13-468599-1", "M002")
    show_all_books()
    show_all_members()

    # PART 9: Delete operations
    print_line()
    print("PART 9: DELETING RECORDS")
    print_line()
    delete_member("M002")
    if not delete_member("M001"):
        print("✗ Cannot delete - Member has borrowed books")
    if not delete_book("978-0-345-39180-3"):
        print("✗ Cannot delete - Book has borrowed copies")
    delete_book("978-0-7432-7356-5")
    show_all_books()
    show_all_members()

    # PART 10: Invalid genre test
    print_line()
    print("PART 10: TESTING INVALID GENRE")
    print_line()
    if not add_book("978-0-000-00000-0", "Invalid Book", "Unknown", "Fantasy", 2):
        print("✗ Cannot add - Invalid genre")
    print_line()
    print("DEMO COMPLETED")
    print_line()

if __name__ == "__main__":
    main_demo()