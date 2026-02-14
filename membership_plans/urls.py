from django.urls import path
from .views import plan_list, add_plan, edit_plan, delete_plan

urlpatterns = [
    path("", plan_list, name="membership_plan_list"),
    path("add/", add_plan, name="add_membership_plan"),
    path("edit/<int:pk>/", edit_plan, name="edit_membership_plan"),
    path("delete/<int:pk>/", delete_plan, name="delete_membership_plan"),
]
