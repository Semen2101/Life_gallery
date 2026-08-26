from django.contrib import admin
from .models import Period, Photo

@admin.register(Period)
class PeriodAdmin(admin.ModelAdmin):
    list_display = ('title', 'date_start', 'date_end', 'order')

@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ('title', 'period', 'date_taken', 'order')
    list_filter = ('period',)