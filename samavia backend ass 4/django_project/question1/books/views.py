from django.http import JsonResponse
from django.shortcuts import get_object_or_404

from .models import Book

FIELDS = ("id", "title", "author", "published_date", "isbn")


def book_list(request):
    return JsonResponse({"books": list(Book.objects.values(*FIELDS))})


def book_detail(request, pk):
    book = get_object_or_404(Book.objects.values(*FIELDS), pk=pk)
    return JsonResponse(book)
