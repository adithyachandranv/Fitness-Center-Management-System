from django.contrib import admin
from .models import Equipment


@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'quantity', 'condition', 'purchase_date', 'last_maintenance_date')
    list_filter = ('category', 'condition')
    search_fields = ('name',)
