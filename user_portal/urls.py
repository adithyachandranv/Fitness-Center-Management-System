from django.urls import path
from .views import (
    portal_login, portal_home, portal_qr, portal_logout,
    portal_metrics, portal_metrics_add, portal_metrics_edit, portal_metrics_delete,
    portal_workout_detail, portal_diet_detail,
)

urlpatterns = [
    path("", portal_home, name="portal_home"),
    path("login/", portal_login, name="portal_login"),
    path("qr/", portal_qr, name="portal_qr"),
    path("logout/", portal_logout, name="portal_logout"),
    path("metrics/", portal_metrics, name="portal_metrics"),
    path("metrics/add/", portal_metrics_add, name="portal_metrics_add"),
    path("metrics/<int:pk>/edit/", portal_metrics_edit, name="portal_metrics_edit"),
    path("metrics/<int:pk>/delete/", portal_metrics_delete, name="portal_metrics_delete"),
    path("workout/", portal_workout_detail, name="portal_workout_detail"),
    path("diet/", portal_diet_detail, name="portal_diet_detail"),
]
