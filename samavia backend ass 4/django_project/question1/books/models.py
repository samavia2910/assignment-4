from django.db import models


class Book(models.Model):
    """A book sold by the bookstore (Question 1: author is plain text)."""

    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    published_date = models.DateField()
    isbn = models.CharField("ISBN", max_length=17, unique=True)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return f"{self.title} by {self.author}"
