from django.db import models
from django.utils.text import slugify

class Period(models.Model):
    title = models.CharField(
        max_length=100,
        verbose_name="Название периода",
        help_text="Например: «Детство», «Школа», «Университет»"
    )
    slug = models.SlugField(
        max_length=100,
        unique=True,
        blank=True,
        verbose_name="Ссылка (заполнится автоматически)"
    )
    date_start = models.DateField(
        verbose_name="Начало периода",
        help_text="Выберите дату, когда этот период начался"
    )
    date_end = models.DateField(
        verbose_name="Конец периода",
        help_text="Выберите дату, когда период закончился"
    )
    short_description = models.TextField(
        max_length=300,
        blank=True,
        verbose_name="Краткое описание (показывается в галерее)",
        help_text="Одно-два предложения, например: «Самое счастливое время»"
    )
    cover_image = models.ImageField(
        upload_to='covers/',
        blank=True,
        null=True,
        verbose_name="Обложка периода",
        help_text="Загрузите главную фотографию этого периода"
    )
    order = models.PositiveIntegerField(
        default=0,
        verbose_name="Порядок сортировки",
        help_text="Чем меньше число, тем выше будет период в списке"
    )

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
    period = models.ForeignKey(
        Period,
        on_delete=models.CASCADE,
        related_name='photos',
        verbose_name="Период"
    )
    image = models.ImageField(
        upload_to='photos/',
        verbose_name="Фотография",
        help_text="Выберите файл изображения (JPG, PNG)"
    )
    title = models.CharField(
        max_length=200,
        verbose_name="Заголовок воспоминания",
        help_text="Например: «Мой первый велосипед»"
    )
    full_story = models.TextField(
        verbose_name="Полная история",
        help_text="Напишите подробный рассказ об этом моменте"
    )
    date_taken = models.DateField(
        verbose_name="Дата съёмки"
    )
    latitude = models.DecimalField(
        max_digits=9,
        decimal_places=6,
        blank=True,
        null=True,
        verbose_name="Широта (если знаете)",
        help_text="Можно оставить пустым, затем добавите позже"
    )
    longitude = models.DecimalField(
        max_digits=9,
        decimal_places=6,
        blank=True,
        null=True,
        verbose_name="Долгота (если знаете)",
        help_text="Можно оставить пустым"
    )
    order = models.PositiveIntegerField(
        default=0,
        verbose_name="Порядок внутри периода",
        help_text="Чем меньше число, тем выше фото в списке"
    )

    class Meta:
        ordering = ['order']
        verbose_name = "Фотография"
        verbose_name_plural = "Фотографии"

    def __str__(self):
        return self.title