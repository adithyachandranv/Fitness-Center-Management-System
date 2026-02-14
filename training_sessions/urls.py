from django.urls import path
from .views import (
    trainer_list, add_trainer, edit_trainer, delete_trainer,
    session_list, add_session, edit_session, delete_session,
)

urlpatterns = [
    # Trainers
    path("trainers/", trainer_list, name="trainer_list"),
    path("trainers/add/", add_trainer, name="add_trainer"),
    path("trainers/edit/<int:pk>/", edit_trainer, name="edit_trainer"),
    path("trainers/delete/<int:pk>/", delete_trainer, name="delete_trainer"),
    # Sessions
    path("", session_list, name="session_list"),
    path("add/", add_session, name="add_session"),
    path("edit/<int:pk>/", edit_session, name="edit_session"),
    path("delete/<int:pk>/", delete_session, name="delete_session"),
]
