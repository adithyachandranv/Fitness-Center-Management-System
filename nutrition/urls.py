from django.urls import path
from .views import diet_list, add_diet, edit_diet, delete_diet, assign_diet, my_diet

urlpatterns = [
    path("", diet_list, name="diet_list"),
    path("add/", add_diet, name="add_diet"),
    path("edit/<int:pk>/", edit_diet, name="edit_diet"),
    path("delete/<int:pk>/", delete_diet, name="delete_diet"),
    path("assign/<int:member_id>/", assign_diet, name="assign_diet"),
    path("my-diet/", my_diet, name="my_diet"),
]
