# ==========================
# GLOBAL DATA STORAGE
# ==========================
books = {}  # Stores books by ISBN
members = []  # List of library members
GENRES = ("Fiction", "Non-Fiction", "Sci-Fi", "Mystery", "Biography", "Romance", "Thriller")


# ==========================
# BOOK OPERATIONS
# ==========================
def add_book(isbn, title, author, genre, total_copies):
    """
    Add a new book to the catalog if ISBN is unique and genre is valid.
    """
    if isbn in books:
        return False  # ISBN already exists
    if genre not in GENRES:
        return False  # Invalid genre

    books[isbn] = {
        "title": title,
        "author": author,
        "genre": genre,
        "total_copies": total_copies,
        "original_copies": total_copies
    }
    return True


def update_book(isbn, title=None, author=None, genre=None, total_copies=None):
    """
    Update fields of an existing book.
    """
    if isbn not in books:
        return False
    if genre is not None and genre not in GENRES:
        return False

    if title is not None:
        books[isbn]["title"] = title
    if author is not None:
        books[isbn]["author"] = author
    if genre is not None:
        books[isbn]["genre"] = genre
    if total_copies is not None:
        books[isbn]["total_copies"] = total_copies
    return True


def delete_book(isbn):
    """
    Delete a book if all copies are returned.
    """
    if isbn not in books:
        return False
    if books[isbn]["total_copies"] != books[isbn]["original_copies"]:
        return False

    del books[isbn]
    return True


def search_books(query, by="title"):
    """
    Search books by title or author. Case-insensitive.
    """
    query = query.lower()
    results = []

    for isbn, book in books.items():
        if by == "author" and query in book["author"].lower():
            result = book.copy()
            result["isbn"] = isbn
            results.append(result)
        elif by == "title" and query in book["title"].lower():
            result = book.copy()
            result["isbn"] = isbn
            results.append(result)
    return results


def get_all_books():
    """Return all books."""
    return books


def get_book_by_isbn(isbn):
    """Return a specific book by ISBN."""
    return books.get(isbn)


# ==========================
# MEMBER OPERATIONS
# ==========================
def add_member(member_id, name, email):
    """
    Add a new library member if member_id is unique.
    """
    for member in members:
        if member["member_id"] == member_id:
            return False
    members.append({
        "member_id": member_id,
        "name": name,
        "email": email,
        "borrowed_books": []
    })
    return True


def update_member(member_id, name=None, email=None):
    """
    Update fields of an existing member.
    """
    for member in members:
        if member["member_id"] == member_id:
            if name is not None:
                member["name"] = name
            if email is not None:
                member["email"] = email
            return True
    return False


def delete_member(member_id):
    """
    Delete a member if they have no borrowed books.
    """
    for i, member in enumerate(members):
        if member["member_id"] == member_id:
            if member["borrowed_books"]:
                return False
            members.pop(i)
            return True
    return False


def get_all_members():
    """Return all members."""
    return members


def get_member_by_id(member_id):
    """Return a specific member by ID."""
    for member in members:
        if member["member_id"] == member_id:
            return member
    return None


# ==========================
# BORROW / RETURN
# ==========================
def borrow_book(isbn, member_id):
    """
    Borrow a book: check availability and 3-book limit.
    """
    if isbn not in books:
        return False
    if books[isbn]["total_copies"] <= 0:
        return False

    member = get_member_by_id(member_id)
    if member is None or len(member["borrowed_books"]) >= 3:
        return False

    books[isbn]["total_copies"] -= 1
    member["borrowed_books"].append(isbn)
    return True


def return_book(isbn, member_id):
    """
    Return a borrowed book.
    """
    if isbn not in books:
        return False
    member = get_member_by_id(member_id)
    if member is None or isbn not in member["borrowed_books"]:
        return False

    books[isbn]["total_copies"] += 1
    member["borrowed_books"].remove(isbn)
    return True