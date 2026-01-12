from django.db import models

# Create your models here.
class Car(models.Model):
    class Existence(models.TextChoices):
        HAVE = 'have got', 'Bor'
        NOT_HAVE = "have_not_got", "Yo'q"
    class Holat(models.TextChoices):
        TAKEN = 'taken', 'sotilgan'
        NOT_TAKEN = 'not_taken', 'sotilmagan'
    name = models.CharField(max_length=100)
    brend = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    colour = models.CharField(max_length=100)
    price = models.PositiveIntegerField(default=0)
    existence = models.CharField(max_length=100, choices=Existence.choices)
    holati = models.CharField(max_length=100, choices=Holat.choices)
    maximum_seats = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class CarCategory(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    description = models.TextField(max_length=500, blank=True, null=True)

