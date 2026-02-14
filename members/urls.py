from django.urls import path
from .views import (
    member_list, add_member, edit_member, delete_member,
    view_qr_code, download_qr_code,
    member_metrics, member_metrics_edit, member_metrics_delete,
)

urlpatterns = [
    path("", member_list, name="member_list"),
    path("add/", add_member, name="add_member"),
    path("edit/<int:pk>/", edit_member, name="edit_member"),
    path("delete/<int:pk>/", delete_member, name="delete_member"),
    path("qr/<int:pk>/", view_qr_code, name="view_qr_code"),
    path("qr/<int:pk>/download/", download_qr_code, name="download_qr_code"),
    path("<int:pk>/metrics/", member_metrics, name="member_metrics"),
    path("<int:member_pk>/metrics/<int:pk>/edit/", member_metrics_edit, name="member_metrics_edit"),
    path("<int:member_pk>/metrics/<int:pk>/delete/", member_metrics_delete, name="member_metrics_delete"),
]
