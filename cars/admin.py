from django.contrib import admin
from cars.models import Car, CarCategory
# Register your models here.
class CarAdmin(admin.ModelAdmin):
    list_display = ['name', 'brend', 'model', 'colour', 'price', 'existence', "holati", 'created_at']
    search_fields = ['name', 'brend', 'model', 'existence'] 

admin.site.register(Car, CarAdmin)


class CarCategoryAdmin(admin.ModelAdmin):
    list_display = ['car', 'description']

admin.site.register(CarCategory, CarCategoryAdmin)