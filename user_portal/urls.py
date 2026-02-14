from django.urls import path
from .views import (
    portal_login, portal_home, portal_qr, portal_logout,
    portal_metrics, portal_metrics_add, portal_metrics_edit, portal_metrics_delete,
    portal_workout_detail, portal_diet_detail, portal_trainers,
    portal_sessions, portal_session_complete, portal_book_session,
    portal_notifications, portal_notifications_read,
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
    path("trainers/", portal_trainers, name="portal_trainers"),
    path("sessions/", portal_sessions, name="portal_sessions"),
    path("sessions/<int:pk>/complete/", portal_session_complete, name="portal_session_complete"),
    path("book/<int:trainer_pk>/", portal_book_session, name="portal_book_session"),
    path("notifications/", portal_notifications, name="portal_notifications"),
    path("notifications/read/", portal_notifications_read, name="portal_notifications_read"),
]


