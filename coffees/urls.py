from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from . import crud_views

urlpatterns = [
    path("api/login", TokenObtainPairView.as_view(),  name="token_obtain_pair"),
    path("api/token/renew",  TokenRefreshView.as_view(),  name="token_refresh"),
    # friendly endpoints matching many tutorials/tools
    path("token/", TokenObtainPairView.as_view(), name="token_obtain_pair_friendly"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh_friendly"),
    path("template-demo/", crud_views.template_demo, name="template_demo"),
]