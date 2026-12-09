"""Question 1: display one book identified by its primary key.

Usage: python query_book_by_id.py [ID]   (asks for the ID if omitted)
"""
import os
import sys
from pathlib import Path

import django

sys.path.insert(0, str(Path(__file__).resolve().parent))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "bookstore.settings")
django.setup()

from books.models import Book  # noqa: E402


def main():
    raw = sys.argv[1] if len(sys.argv) > 1 else input("Enter book ID: ")
    try:
        book = Book.objects.get(pk=int(raw))
    except ValueError:
        sys.exit(f"Invalid ID: {raw!r} is not a whole number.")
    except Book.DoesNotExist:
        sys.exit(f"No book found with ID {raw}.")

    print(f"Details of book with ID {book.pk}")
    print("-" * 40)
    print(f"Title          : {book.title}")
    print(f"Author         : {book.author}")
    print(f"Published date : {book.published_date:%d %B %Y}")
    print(f"ISBN           : {book.isbn}")


if __name__ == "__main__":
    main()
