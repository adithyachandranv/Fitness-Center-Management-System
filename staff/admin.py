from django.contrib import admin
from .models import Staff


@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'role', 'shift', 'salary', 'is_active')
    list_filter = ('role', 'shift', 'is_active')
    search_fields = ('name', 'phone')
