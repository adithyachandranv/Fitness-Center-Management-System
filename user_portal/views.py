from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import PortalLoginForm, BodyMetricsForm
from .models import BodyMetrics
from members.models import Member
from training_sessions.models import Session
from datetime import date


def portal_login(request):
    if request.user.is_authenticated:
        if hasattr(request.user, 'member'):
            return redirect('portal_home')

        # If user is logged in but has no member profile (e.g. Admin),
        # let them see the login form to switch accounts.

    form = PortalLoginForm(request.POST or None)
    error = None
    warning = None

    if request.user.is_authenticated and request.user.is_staff:
        warning = "You are currently logged in as an Admin. Logging in here will switch you to the Member account."

    if request.method == 'POST' and form.is_valid():
        phone = form.cleaned_data['phone']
        password = form.cleaned_data['password']
        username = f"user_{phone}"

        user = authenticate(request, username=username, password=password)

        if user is not None:
            if hasattr(user, 'member'):
                login(request, user)
                return redirect('portal_home')
            else:
                error = "This account is not linked to a member profile."
        else:
            error = "Invalid phone number or password."

    return render(request, "user_portal/login.html", {"form": form, "error": error, "warning": warning})


@login_required
def portal_home(request):
    if not hasattr(request.user, 'member'):
        return redirect('portal_login')

    member = request.user.member
    today = date.today()

    upcoming_sessions = Session.objects.filter(
        member=member,
        date__gte=today,
        status='Scheduled'
    ).order_by('date', 'start_time')

    context = {
        "member": member,
        "upcoming_sessions": upcoming_sessions,
        "today": today
    }
    return render(request, "user_portal/dashboard.html", context)


@login_required
def portal_qr(request):
    if not hasattr(request.user, 'member'):
        return redirect('portal_login')

    member = request.user.member
    if not member.qr_code:
        member.generate_qr_code()

    return render(request, "user_portal/qr.html", {"member": member})


def portal_logout(request):
    logout(request)
    return redirect('portal_login')


# ── Body Metrics Views ──────────────────────────────────────────────

@login_required
def portal_metrics(request):
    if not hasattr(request.user, 'member'):
        return redirect('portal_login')

    member = request.user.member
    metrics = BodyMetrics.objects.filter(member=member)

    return render(request, "user_portal/metrics.html", {
        "member": member,
        "metrics": metrics
    })


@login_required
def portal_metrics_add(request):
    if not hasattr(request.user, 'member'):
        return redirect('portal_login')

    member = request.user.member

    if request.method == 'POST':
        form = BodyMetricsForm(request.POST)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.member = member
            entry.save()
            return redirect('portal_metrics')
    else:
        form = BodyMetricsForm(initial={'date': date.today()})

    return render(request, "user_portal/metrics_form.html", {
        "form": form,
        "title": "Add Metrics",
        "member": member
    })


@login_required
def portal_metrics_edit(request, pk):
    if not hasattr(request.user, 'member'):
        return redirect('portal_login')

    member = request.user.member
    entry = get_object_or_404(BodyMetrics, pk=pk, member=member)

    if request.method == 'POST':
        form = BodyMetricsForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            return redirect('portal_metrics')
    else:
        form = BodyMetricsForm(instance=entry)

    return render(request, "user_portal/metrics_form.html", {
        "form": form,
        "title": "Edit Metrics",
        "member": member
    })


@login_required
def portal_metrics_delete(request, pk):
    if not hasattr(request.user, 'member'):
        return redirect('portal_login')

    member = request.user.member
    entry = get_object_or_404(BodyMetrics, pk=pk, member=member)

    if request.method == 'POST':
        entry.delete()
    return redirect('portal_metrics')


# ── Workout & Diet Detail Views ─────────────────────────────────────

@login_required
def portal_workout_detail(request):
    if not hasattr(request.user, 'member'):
        return redirect('portal_login')

    member = request.user.member
    return render(request, "user_portal/workout_detail.html", {"member": member})


@login_required
def portal_diet_detail(request):
    if not hasattr(request.user, 'member'):
        return redirect('portal_login')

    member = request.user.member
    return render(request, "user_portal/diet_detail.html", {"member": member})
