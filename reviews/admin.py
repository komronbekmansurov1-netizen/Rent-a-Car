from django.contrib import admin
from reviews.models import CarReview
# Register your models here.
class CarReviewAdmin(admin.ModelAdmin):
    list_display = ['rating', 'comment']
    search_fields = ['rating']
    list_filter = ['rating']

admin.site.register(CarReview, CarReviewAdmin)