from django import forms 
from.models import Coffee

class CoffeeForm(forms.ModelForm):
    class Meta:
        model = Coffee
        fields = ["name", "category",  "description", "image",  "price",  "discount",  "size_type",  "stock_count",  "rating"]