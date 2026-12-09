"""Insert sample authors and books. Safe to run more than once."""
import os
import sys
from pathlib import Path

import django

sys.path.insert(0, str(Path(__file__).resolve().parent))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "library.settings")
django.setup()

from datetime import date  # noqa: E402

from catalog.models import Author, Book  # noqa: E402

# (name, birth date, country)
AUTHORS = [
    ("George Orwell", date(1903, 6, 25), "United Kingdom"),
    ("Jane Austen", date(1775, 12, 16), "England"),
    ("Chinua Achebe", date(1930, 11, 16), "Nigeria"),
    ("Harper Lee", date(1926, 4, 28), "United States"),
]

# (title, author name, first publication date, ISBN of a paperback edition)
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
    authors = {}
    for name, birth_date, country in AUTHORS:
        authors[name], _ = Author.objects.update_or_create(
            name=name,
            defaults={"birth_date": birth_date, "country": country},
        )
    for title, author_name, published_date, isbn in BOOKS:
        Book.objects.update_or_create(
            isbn=isbn,
            defaults={
                "title": title,
                "author": authors[author_name],
                "published_date": published_date,
            },
        )
    print(f"Authors in database: {Author.objects.count()}")
    print(f"Books in database  : {Book.objects.count()}")


if __name__ == "__main__":
    main()
