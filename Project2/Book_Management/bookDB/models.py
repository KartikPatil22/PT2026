from django.db import models

# Create your models here.
class Books(models.Model):
    name = models.CharField(max_length=100)
    author = models.CharField(max_length=20)
    publisher = models.CharField(max_length=20)
    year = models.PositiveIntegerField()

    def __str__(self):
        return self.name
