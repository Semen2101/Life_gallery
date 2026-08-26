from django.contrib import admin
from .models import Period, Photo

# --- Настройка отображения списка периодов ---
@admin.register(Period)
class PeriodAdmin(admin.ModelAdmin):
    list_display = ('title', 'date_start', 'date_end', 'order')
    list_editable = ('order',)          # можно менять порядок прямо в списке
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'short_description')
    fieldsets = (
        (None, {
            'fields': ('title', 'slug', 'short_description')
        }),
        ('Даты', {
            'fields': ('date_start', 'date_end')
        }),
        ('Оформление', {
            'fields': ('cover_image', 'order')
        }),
    )
    # Добавляем возможность добавлять фото прямо из периода (Inline)
    inlines = []

# --- Inline для фото внутри периода ---
class PhotoInline(admin.TabularInline):
    model = Photo
    extra = 1          # пустая строка для нового фото
    fields = ('image', 'title', 'date_taken', 'order')
    ordering = ('order',)
    show_change_link = True   # позволяет перейти к полному редактированию фото

# Подключаем Inline к PeriodAdmin
PeriodAdmin.inlines = [PhotoInline]

# --- Настройка отображения списка фото ---
@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ('title', 'period', 'date_taken', 'order')
    list_editable = ('order',)
    list_filter = ('period', 'date_taken')
    search_fields = ('title', 'full_story')
    fieldsets = (
        (None, {
            'fields': ('period', 'title', 'full_story')
        }),
        ('Файл и дата', {
            'fields': ('image', 'date_taken')
        }),
        ('Координаты (для карты)', {
            'fields': ('latitude', 'longitude'),
            'classes': ('collapse',)   # это сворачивает блок, чтобы не отвлекал
        }),
        ('Сортировка', {
            'fields': ('order',)
        }),
    )