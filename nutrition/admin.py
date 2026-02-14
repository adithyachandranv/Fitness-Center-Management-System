from django.contrib import admin
from .models import DietPlan


@admin.register(DietPlan)
class DietPlanAdmin(admin.ModelAdmin):
    list_display = ('name', 'goal', 'calories_per_day', 'created_at')
    list_filter = ('goal',)
    search_fields = ('name',)
