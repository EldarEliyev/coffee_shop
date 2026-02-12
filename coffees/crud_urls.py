from django.urls import path
from.import crud_views

urlpatterns = [
    path("coffee_list/", crud_views.coffee_list,  name="coffee_list"),
    path("add_coffee/",  crud_views.add_coffee,  name="add_coffee"),
    path("coffee/<int:coffee_id>/",  crud_views.coffee_detail, name="coffee_detail"),
    path("coffee/<int:coffee_id>/edit/", crud_views.update_coffee, name="update_coffee"),
    path("coffee/<int:coffee_id>/delete/",  crud_views.delete_coffee, name="delete_coffee"),
    
]