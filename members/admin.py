from django.contrib import admin
from .models import Member

# Register your models here.


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'join_date', 'expiry_date')
