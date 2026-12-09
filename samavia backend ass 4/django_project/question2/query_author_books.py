"""Question 2: display an author's details and the books they wrote.

Usage: python query_author_books.py [AUTHOR_ID]   (asks if omitted)
"""
import os
import sys
from pathlib import Path

import django

sys.path.insert(0, str(Path(__file__).resolve().parent))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "library.settings")
django.setup()

from catalog.models import Author  # noqa: E402


def main():
    raw = sys.argv[1] if len(sys.argv) > 1 else input("Enter author ID: ")
    try:
        author = Author.objects.prefetch_related("books").get(pk=int(raw))
    except ValueError:
        sys.exit(f"Invalid ID: {raw!r} is not a whole number.")
    except Author.DoesNotExist:
        sys.exit(f"No author found with ID {raw}.")

    print(f"Author ID  : {author.pk}")
    print(f"Name       : {author.name}")
    print(f"Birth date : {author.birth_date:%d %B %Y}")
    print(f"Country    : {author.country}")
    print(f"\nBooks written by {author.name}:")
    books = author.books.all()  # reverse side of the ForeignKey
    if not books:
        print("  (no books recorded)")
    for number, book in enumerate(books, start=1):
        print(
            f"  {number}. {book.title} "
            f"(published {book.published_date.isoformat()}, ISBN {book.isbn})"
        )


if __name__ == "__main__":
    main()
