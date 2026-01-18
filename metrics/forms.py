from django import forms

from .models import Metric


class MetricForm(forms.ModelForm):
    class Meta:
        model = Metric
        fields = ("name",)

    def clean_name(self):
        name = self.cleaned_data.get("name")
        if Metric.objects.filter(name=name).exists():
            raise forms.ValidationError("метрика с таким именем уже используется")

        return name
