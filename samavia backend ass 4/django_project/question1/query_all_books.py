"""Question 1: display a list of all books."""
import os
import sys
from pathlib import Path

import django

sys.path.insert(0, str(Path(__file__).resolve().parent))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "bookstore.settings")
django.setup()

from books.models import Book  # noqa: E402


def main():
    books = Book.objects.all()
    if not books:
        print("No books found. Run populate_data.py first.")
        return
    print(f"{'ID':<4}{'Title':<24}{'Author':<16}{'Published':<12}ISBN")
    print("-" * 73)
    for book in books:
        print(
            f"{book.id:<4}{book.title:<24}{book.author:<16}"
            f"{book.published_date.isoformat():<12}{book.isbn}"
        )
    print(f"\nTotal books: {books.count()}")


if __name__ == "__main__":
    main()
