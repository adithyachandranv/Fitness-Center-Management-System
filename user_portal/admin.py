from django.contrib import admin
from .models import BodyMetrics


@admin.register(BodyMetrics)
class BodyMetricsAdmin(admin.ModelAdmin):
    list_display = ('member', 'date', 'weight', 'height', 'body_fat_percentage')
    list_filter = ('member', 'date')
    search_fields = ('member__name',)
