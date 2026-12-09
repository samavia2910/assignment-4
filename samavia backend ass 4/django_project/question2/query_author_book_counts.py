"""Question 2: list all authors with the number of books by each."""
import os
import sys
from pathlib import Path

import django

sys.path.insert(0, str(Path(__file__).resolve().parent))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "library.settings")
django.setup()

from django.db.models import Count  # noqa: E402

from catalog.models import Author  # noqa: E402


def main():
    authors = Author.objects.annotate(book_count=Count("books")).order_by("id")
    if not authors:
        print("No authors found. Run populate_data.py first.")
        return
    print(f"{'ID':<4}{'Author':<18}{'Country':<18}Books")
    print("-" * 45)
    for author in authors:
        print(
            f"{author.pk:<4}{author.name:<18}{author.country:<18}"
            f"{author.book_count}"
        )
    print(f"\nTotal authors: {len(authors)}")


if __name__ == "__main__":
    main()
