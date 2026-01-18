from django.contrib import admin

from .models import Category, Metric, Tag


@admin.register(Metric)
class MetricAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "category",
        "value",
        "created_at",
    )
    list_filter = (
        "category",
        "tags",
    )
    search_fields = ("name",)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


class MetricTagInline(admin.TabularInline):
    model = Metric.tags.through
    extra = 0
    verbose_name = "Метрика"
    verbose_name_plural = "Метрики"


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("name",)
    inlines = (MetricTagInline,)
