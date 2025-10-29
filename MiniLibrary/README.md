# Mini Library Management System

---

## Overview
This is a Mini Library Management System implemented in Python.  
The system allows you to:

- Add, update, delete books and members
- Borrow and return books
- Search books by title or author
- Enforce borrowing limits (maximum 3 books per member)
- Validate genres and unique IDs

All data is stored in memory using Python lists, dictionaries, and tuples (no external database required).

---

## Project Structure
Mini-Library/
│
├── operations.py       # Core library functions (CRUD & borrow/return)
├── demo.py             # Demonstration script showing realistic scenarios
├── tests.py            # Unit tests for core functionality
├── README.md           # This file
├── UML.png             # Hand-drawn UML diagram (scanned)
├── DesignRationale.pdf # Design rationale and explanations
└── submission.txt      # Repository URL, tag, and file list
---

## How to Run

1. Ensure *Python 3.12+* is installed.  
2. Open terminal or PyCharm in the Mini-Library folder.  

*Run the demo script:*
```bash
python demo.py
python tests.py
Expected results:
	•	demo.py → Sequential output showing system operations, ending with “DEMO COMPLETED”.
	•	tests.py → All tests should pass, ending with exit code 0.

⸻

Features
	•	Add books with unique ISBNs and valid genres
	•	Register library members with unique IDs
	•	Borrow/return books with availability checks
	•	Update book and member information
	•	Delete books or members only if valid (no borrowed books)
	•	Search by book title or author (case-insensitive)

⸻

Notes
	•	All code follows PEP8 conventions.
	•	Only functions, lists, dictionaries, and tuples are used (no classes or OOP).
	•	Designed for console-based interaction.