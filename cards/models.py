from django.db import models

class Card(models.Model):
    term = models.CharField(max_length=100)
    definition = models.TextField()
    example = models.TextField(blank=True)

    def __str__(self):
        return self.term
