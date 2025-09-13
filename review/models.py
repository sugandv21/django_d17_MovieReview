from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Movie(models.Model):
    title = models.CharField(max_length=250)
    description = models.TextField(blank=True)
    genres = models.ManyToManyField(Genre, related_name='movies', blank=True)
    actors = models.CharField(max_length=500, blank=True,
                              help_text="Comma-separated actor names")
    released_at = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Review(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='reviews')
    reviewer = models.CharField(max_length=150)   # simple reviewer name; substitute with FK to User if desired
    rating = models.PositiveSmallIntegerField()   # 1..10 (or whatever scale)
    content = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.movie.title} — {self.reviewer} ({self.rating})"
