from django.db import models
from django.utils.text import slugify

class Period(models.Model):
    title = models.CharField(max_length=100, verbose_name="Название периода")
    slug = models.SlugField(max_length=100, unique=True, blank=True, verbose_name="URL-идентификатор")
    date_start = models.DateField(verbose_name="Дата начала")
    date_end = models.DateField(verbose_name="Дата окончания")
    short_description = models.TextField(max_length=300, blank=True, verbose_name="Краткое описание")
    cover_image = models.ImageField(upload_to='covers/', blank=True, null=True, verbose_name="Обложка")
    order = models.PositiveIntegerField(default=0, verbose_name="Порядок сортировки")

    class Meta:
        ordering = ['order']  # сортировка по порядку
        verbose_name = "Период"
        verbose_name_plural = "Периоды"

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        # Автоматически генерируем slug из названия, если не заполнен
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)