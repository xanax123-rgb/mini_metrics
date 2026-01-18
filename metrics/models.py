from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ("name",)
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name


class Tag(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ("name",)
        verbose_name = "Тег"
        verbose_name_plural = "Теги"

    def __str__(self):
        return self.name


class Metric(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="metrics",
        verbose_name="Категория",
    )
    tags = models.ManyToManyField(
        Tag, related_name="metrics", verbose_name="Теги", blank=True
    )
    name = models.CharField(max_length=100, unique=True, verbose_name="Название")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    value = models.PositiveIntegerField(default=0, verbose_name="Значение")

    class Meta:
        ordering = ("-created_at",)
        verbose_name = "Метрика"
        verbose_name_plural = "Метрики"

    def __str__(self):
        return self.name
