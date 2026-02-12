from django.urls import path, include
from rest_framework.routers import DefaultRouter
from.views import CoffeeViewSet

router = DefaultRouter()
router.register(r"coffee",  CoffeeViewSet, basename="coffee")

urlpatterns = [
    path("coffee_api/", include(router.urls))
]