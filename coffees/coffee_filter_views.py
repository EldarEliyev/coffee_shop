from rest_framework import filters, viewsets
from django_filters.rest_framework import DjangoFilterBackend
from.models import Coffee
from.serializers import CoffeeSerializer

class CoffeeViewSet(viewsets.ModelViewSet):
    queryset = Coffee.objects.all()
    serializer_class = CoffeeSerializer

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]

    filterset_fields = ["has_stock",  "price"]
    search_fields = ["name",  "description"]
    ordering_fields = ["name",  "price"]
    