from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import MetricForm
from .models import Category, Metric


def list(request):
    categories = Category.objects.all()
    metrics = Metric.objects.select_related("category").prefetch_related("tags")

    category_name = None

    if "category" in request.GET:
        category_id = request.GET["category"]
        category_name = get_object_or_404(Category, pk=category_id)
        metrics = metrics.filter(category__id=category_id)

    context = {
        "categories": categories,
        "metrics": metrics,
        "category_name": category_name,
    }

    return render(request, "metrics/list.html", context)


def detail(request, pk: int):
    metric = get_object_or_404(Metric.objects.select_related("category"), pk=pk)

    if metric.category:
        category_metrics = metric.category.metrics.all().exclude(pk=metric.pk)
    else:
        category_metrics = []

    context = {"metric": metric, "category_metrics": category_metrics}
    return render(request, "metrics/detail.html", context)


def create(request):
    if request.method == "POST":
        form = MetricForm(request.POST)
        if form.is_valid():
            form.save()

            messages.success(request, "✅ Метрика создана!")
            return redirect("metrics:list")
    else:
        form = MetricForm()

    return render(request, "metrics/create.html", {"form": form})


def edit(request, pk):
    metric = get_object_or_404(Metric, pk=pk)

    if request.method == "POST":
        form = MetricForm(request.POST, instance=metric)
        if form.is_valid():
            form.save()

            messages.success(request, "✏️ Метрика обновлена!")
            return redirect("metrics:list")
    else:
        form = MetricForm(instance=metric)

    return render(request, "metrics/edit.html", {"form": form})


def delete(request, pk):
    metric = get_object_or_404(Metric, pk=pk)

    if request.method == "POST":
        metric.delete()

        messages.success(request, "🗑 Метрика удалена навсегда")
        return redirect("metrics:list")

    elif request.method == "GET":
        return render(request, "metrics/confirm_delete.html", {"metric": metric})
