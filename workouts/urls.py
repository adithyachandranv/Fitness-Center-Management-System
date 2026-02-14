from django.urls import path
from .views import plan_list, add_plan, edit_plan, delete_plan, assign_plan, my_plan

urlpatterns = [
    path("", plan_list, name="plan_list"),
    path("add/", add_plan, name="add_plan"),
    path("edit/<int:pk>/", edit_plan, name="edit_plan"),
    path("delete/<int:pk>/", delete_plan, name="delete_plan"),
    path("assign/<int:member_id>/", assign_plan, name="assign_plan"),
    path("my-plan/", my_plan, name="my_plan"),
]
