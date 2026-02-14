from django.urls import path
from .views import equipment_list, add_equipment, edit_equipment, delete_equipment

urlpatterns = [
    path("", equipment_list, name="equipment_list"),
    path("add/", add_equipment, name="add_equipment"),
    path("edit/<int:pk>/", edit_equipment, name="edit_equipment"),
    path("delete/<int:pk>/", delete_equipment, name="delete_equipment"),
]
