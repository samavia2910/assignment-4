from datetime import date

from django.db import models
from django.db.models import Count
from django.test import TestCase
from django.urls import reverse

from .models import Author, Book


class AuthorBookTests(TestCase):
    def setUp(self):
        self.austen = Author.objects.create(
            name="Jane Austen",
            birth_date=date(1775, 12, 16),
            country="England",
        )
        self.no_books = Author.objects.create(
            name="New Author",
            birth_date=date(1990, 1, 1),
            country="Pakistan",
        )
        for title, isbn in [("Emma", "1"), ("Persuasion", "2")]:
            Book.objects.create(
                title=title,
                author=self.austen,
                published_date=date(1815, 1, 1),
                isbn=isbn,
            )

    def test_field_types(self):
        for name, field_type in [
            ("name", models.CharField),
            ("birth_date", models.DateField),
            ("country", models.CharField),
        ]:
            self.assertIs(type(Author._meta.get_field(name)), field_type)

    def test_foreign_key(self):
        field = Book._meta.get_field("author")
        self.assertIsInstance(field, models.ForeignKey)
        self.assertIs(field.related_model, Author)
        self.assertEqual(Book.objects.get(isbn="1").author, self.austen)
        self.assertEqual(
            [b.title for b in self.austen.books.all()],
            ["Emma", "Persuasion"],
        )

    def test_book_counts_include_zero(self):
        counts = {
            a.name: a.book_count
            for a in Author.objects.annotate(book_count=Count("books"))
        }
        self.assertEqual(counts, {"Jane Austen": 2, "New Author": 0})

    def test_cascade_delete(self):
        self.austen.delete()
        self.assertEqual(Book.objects.count(), 0)

    def test_views(self):
        data = self.client.get(reverse("author-list")).json()
        self.assertEqual(
            [a["book_count"] for a in data["authors"]], [2, 0]
        )
        url = reverse("author-detail", args=[self.austen.pk])
        self.assertEqual(len(self.client.get(url).json()["books"]), 2)
        url = reverse("author-detail", args=[999])
        self.assertEqual(self.client.get(url).status_code, 404)
