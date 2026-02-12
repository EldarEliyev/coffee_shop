from django.shortcuts import render, redirect, get_object_or_404
from rest_framework.generics import ListAPIView
from rest_framework.pagination import PageNumberPagination
from.models import Coffee
from.serializers import CoffeeSerializer
from rest_framework import viewsets

class CoffeePagination(PageNumberPagination):
    page_size = 20
    page_size_query_param = 'page_size'

class CoffeeViewSet(viewsets.ModelViewSet):
    queryset = Coffee.objects.all()
    serializer_class = CoffeeSerializer
    pagination_class = CoffeePagination
