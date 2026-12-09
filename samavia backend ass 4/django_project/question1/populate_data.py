"""Insert sample books. Safe to run more than once."""
import os
import sys
from pathlib import Path

import django

sys.path.insert(0, str(Path(__file__).resolve().parent))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "bookstore.settings")
django.setup()

from datetime import date  # noqa: E402

from books.models import Book  # noqa: E402

# (title, author, first publication date, ISBN of a paperback edition)
BOOKS = [
    ("Animal Farm", "George Orwell",
     date(1945, 8, 17), "978-0-451-52634-2"),
    ("Nineteen Eighty-Four", "George Orwell",
     date(1949, 6, 8), "978-0-451-52493-5"),
    ("Pride and Prejudice", "Jane Austen",
     date(1813, 1, 28), "978-0-14-143951-8"),
    ("Emma", "Jane Austen",
     date(1815, 12, 23), "978-0-14-143958-7"),
    ("Things Fall Apart", "Chinua Achebe",
     date(1958, 6, 17), "978-0-385-47454-2"),
    ("To Kill a Mockingbird", "Harper Lee",
     date(1960, 7, 11), "978-0-06-112008-4"),
]


def main():
    for title, author, published_date, isbn in BOOKS:
        _, created = Book.objects.update_or_create(
            isbn=isbn,
            defaults={
                "title": title,
                "author": author,
                "published_date": published_date,
            },
        )
        print(f"{'Added' if created else 'Updated'}: {title}")
    print(f"Total books in database: {Book.objects.count()}")


if __name__ == "__main__":
    main()
