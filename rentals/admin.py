from django.contrib import admin
from rentals.models import Rental
# Register your models here.
class RentalAdmin(admin.ModelAdmin):
    list_display = ['user', 'car', 'deadline']
    search_fields = ['user', 'car']
    list_filter = ['user', 'car']

admin.site.register(Rental, RentalAdmin)