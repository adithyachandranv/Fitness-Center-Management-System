from django.urls import path
from .views import staff_list, add_staff, edit_staff, delete_staff

urlpatterns = [
    path("", staff_list, name="staff_list"),
    path("add/", add_staff, name="add_staff"),
    path("edit/<int:pk>/", edit_staff, name="edit_staff"),
    path("delete/<int:pk>/", delete_staff, name="delete_staff"),
]
