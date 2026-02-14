from django.contrib import admin
from .models import WorkoutPlan


@admin.register(WorkoutPlan)
class WorkoutPlanAdmin(admin.ModelAdmin):
    list_display = ('name', 'difficulty', 'duration_weeks', 'created_at')
    list_filter = ('difficulty',)
    search_fields = ('name',)
