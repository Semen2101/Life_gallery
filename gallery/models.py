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
        ordering = ['order']
        verbose_name = "Период"
        verbose_name_plural = "Периоды"

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class Photo(models.Model):
    period = models.ForeignKey(Period, on_delete=models.CASCADE, related_name='photos', verbose_name="Период")
    image = models.ImageField(upload_to='photos/', verbose_name="Фото")
    title = models.CharField(max_length=200, verbose_name="Заголовок истории")
    full_story = models.TextField(verbose_name="Полная история")
    date_taken = models.DateField(verbose_name="Дата съёмки")
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True, verbose_name="Широта")
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True, verbose_name="Долгота")
    order = models.PositiveIntegerField(default=0, verbose_name="Порядок внутри периода")

    class Meta:
        ordering = ['order']
        verbose_name = "Фото"
        verbose_name_plural = "Фото"

    def __str__(self):
        return self.title