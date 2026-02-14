from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from datetime import date
from members.models import Member
# Create your views here.


def admin_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_staff:
            login(request, user)
            return redirect("admin_dashboard")
        else:
            messages.error(request, "Invalid admin credentials")

    return render(request, "accounts/admin_login.html")


def is_admin(user):
    return user.is_staff


@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    return render(request, "accounts/admin_dashboard.html")


def is_admin(user):
    return user.is_staff


@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    today = date.today()

    total_members = Member.objects.count()
    active_members = Member.objects.filter(expiry_date__gte=today).count()
    expired_members = Member.objects.filter(expiry_date__lt=today).count()

    context = {
        'total_members': total_members,
        'active_members': active_members,
        'expired_members': expired_members,
        'today_attendance': 0,  # will connect later
    }

    return render(request, "accounts/admin_dashboard.html", context)
