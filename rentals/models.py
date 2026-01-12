from django.db import models
from users.models import User
from cars.models import Car
# Create your models here.

class Rental(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'kutilmoqda'
        CONFIRMED = 'confirmed', 'tasdiqlangan'
        RETURNED = 'returned', 'qaytarilgan'
        CANCELLED = 'cancelled', 'Bekor qilingan'
    class Deadline(models.TextChoices):
        DAYS = 'days', 'kunlar'
        MONTHS = 'months', 'oylar'
        YEARS = 'years', 'yillar'
    class Holat(models.TextChoices):
        TAKEN = 'taken', 'olingan'
        NOT_TAKEN = 'not_taken', 'olinmagan'
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    deadline = models.CharField(max_length=100, choices=Deadline.choices)
    holat = models.CharField(max_length=100, choices=Holat.choices)
    status = models.CharField(max_length=100, choices=Status.choices)

    def __str__(self):
        return self.user.username