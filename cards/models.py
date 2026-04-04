from django.db import models


class Card(models.Model):
    CATEGORY_CHOICES = [
        ("parts", "Boat Parts"),
        ("actions", "Actions"),
        ("wind", "Wind"),
        ("general", "General"),
    ]

    term = models.CharField(max_length=100)
    definition = models.TextField()
    example = models.TextField(blank=True)
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default="general"
    )
    is_favorite = models.BooleanField(default=False)

    def __str__(self):
        return self.term