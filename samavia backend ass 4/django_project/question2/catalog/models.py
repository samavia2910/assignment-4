from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=100)
    birth_date = models.DateField()
    country = models.CharField(max_length=60)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return self.name


class Book(models.Model):
    """Question 2: author is now a ForeignKey to the Author model."""

    title = models.CharField(max_length=200)
    author = models.ForeignKey(
        Author,
        on_delete=models.CASCADE,
        related_name="books",
    )
    published_date = models.DateField()
    isbn = models.CharField("ISBN", max_length=17, unique=True)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return f"{self.title} by {self.author.name}"
