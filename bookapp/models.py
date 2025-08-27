from django.db import models

# Create your models here.

class BookRecord(models.Model):
    title = models.CharField(max_length = 100)
    author = models.CharField(max_length = 100)
    isbn = models.CharField(max_length = 13, unique=True)
    published_date = models.DateField(max_length = 12)
    genre = models.CharField(max_length = 150)
    date_added = models.DateField(max_length = 150)

    def __str__(self):
        return self.title

