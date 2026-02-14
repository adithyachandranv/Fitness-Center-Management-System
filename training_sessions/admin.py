from django.contrib import admin
from .models import Trainer, Session


@admin.register(Trainer)
class TrainerAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'specialization', 'is_active')
    list_filter = ('specialization', 'is_active')
    search_fields = ('name', 'phone')


@admin.register(Session)
class SessionAdmin(admin.ModelAdmin):
    list_display = ('trainer', 'member', 'date', 'start_time', 'status')
    list_filter = ('status', 'date', 'trainer')
    search_fields = ('trainer__name', 'member__name')
