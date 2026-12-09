from datetime import date

from django.db import IntegrityError, models
from django.test import TestCase
from django.urls import reverse

from .models import Book


class BookTests(TestCase):
    def setUp(self):
        self.book = Book.objects.create(
            title="Emma",
            author="Jane Austen",
            published_date=date(1815, 12, 23),
            isbn="978-0-14-143958-7",
        )

    def test_field_types(self):
        expected = {
            "title": models.CharField,
            "author": models.CharField,
            "published_date": models.DateField,
            "isbn": models.CharField,
        }
        for name, field_type in expected.items():
            self.assertIs(type(Book._meta.get_field(name)), field_type)

    def test_get_by_primary_key(self):
        self.assertEqual(Book.objects.get(pk=self.book.pk).title, "Emma")

    def test_missing_primary_key(self):
        with self.assertRaises(Book.DoesNotExist):
            Book.objects.get(pk=999)

    def test_isbn_is_unique(self):
        with self.assertRaises(IntegrityError):
            Book.objects.create(
                title="Copy",
                author="X",
                published_date=date(2000, 1, 1),
                isbn=self.book.isbn,
            )

    def test_views(self):
        data = self.client.get(reverse("book-list")).json()
        self.assertEqual(len(data["books"]), 1)
        url = reverse("book-detail", args=[self.book.pk])
        self.assertEqual(self.client.get(url).json()["title"], "Emma")
        url = reverse("book-detail", args=[999])
        self.assertEqual(self.client.get(url).status_code, 404)
