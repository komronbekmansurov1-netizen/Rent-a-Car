from django.db import models

# Create your models here.
class CarReview(models.Model):
    Rating_choice = [
        (1, '1'),
        (2, '2'),
        (3, '3'),
        (4, '4'),
        (5, '5'),
    ]
    comment = models.TextField(max_length=500)
    rating = models.CharField(max_length=100, choices=Rating_choice)


