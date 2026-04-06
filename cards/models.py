"""Models for NautCards"""

from django.db import models


class Card(models.Model):

    term = models.CharField(max_length=100)
    definition = models.TextField()
    example = models.TextField(blank=True)
    is_favorite = models.BooleanField(default=False)

    def __str__(self):
        return self.term