from rest_framework import serializers
from.models import Coffee

class CoffeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Coffee
        # expose useful fields that actually exist on the model
        fields = [
            "id",
            "name",
            "description",
            "category",
            "image",
            "price",
            "size_type",
            "discount",
            "stock_count",
            "rating",
            "created_at",
            "updated_at",
        ]