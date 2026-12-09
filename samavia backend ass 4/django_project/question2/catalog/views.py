from django.db.models import Count
from django.http import JsonResponse
from django.shortcuts import get_object_or_404

from .models import Author


def author_list(request):
    authors = Author.objects.annotate(book_count=Count("books")).order_by("id")
    return JsonResponse(
        {"authors": list(authors.values("id", "name", "book_count"))}
    )


def author_detail(request, pk):
    author = get_object_or_404(Author, pk=pk)
    return JsonResponse(
        {
            "id": author.pk,
            "name": author.name,
            "birth_date": author.birth_date,
            "country": author.country,
            "books": list(
                author.books.values("id", "title", "published_date", "isbn")
            ),
        }
    )
