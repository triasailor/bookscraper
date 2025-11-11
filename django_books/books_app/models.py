from django.db import models

# Create your models here.

class Book(models.Model):
    title = models.CharField(max_length=255)
    price = models.CharField(max_length=50)
    rating = models.CharField(max_length=20)
    detail_url = models.URLField(max_length=500)

    def __str__(self):
        return self.title

