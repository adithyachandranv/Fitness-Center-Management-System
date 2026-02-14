from django.urls import path
from .views import attendance_list, delete_attendance, scan_qr, process_scan

urlpatterns = [
    path("", attendance_list, name="attendance_list"),
    path("delete/<int:pk>/", delete_attendance, name="delete_attendance"),
    path("scan/", scan_qr, name="scan_qr"),
    path("process-scan/", process_scan, name="process_scan"),
]
