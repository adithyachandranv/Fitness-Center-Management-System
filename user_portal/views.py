from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.exceptions import ValidationError
from functools import wraps
from .forms import PortalLoginForm, BodyMetricsForm
from .models import BodyMetrics, Notification, NotificationRead
from members.models import Member
from training_sessions.models import Session, Trainer
from datetime import date, datetime, timedelta


def active_plan_required(view_func):
    """Decorator: redirect to home if member has no active plan."""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if hasattr(request.user, 'member'):
            member = request.user.member
            if not member.membership_plan or not member.is_active():
                messages.error(request, 'Your plan is inactive. Please renew to access this feature.')
                return redirect('portal_home')
        return view_func(request, *args, **kwargs)
    return wrapper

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

    trainers = Trainer.objects.filter(is_active=True).order_by('name')[:10]

    has_active_plan = member.membership_plan and member.is_active()

    context = {
        "member": member,
        "upcoming_sessions": upcoming_sessions,
        "trainers": trainers,
        "today": today,
        "has_active_plan": has_active_plan,
    }
    return render(request, "user_portal/dashboard.html", context)


@login_required
@active_plan_required
def portal_qr(request):
    if not hasattr(request.user, 'member'):
        return redirect('portal_login')

    member = request.user.member

    if not member.membership_plan or not member.is_active():
        messages.error(request, 'No active plan. Please renew your membership.')
        return redirect('portal_home')

    if not member.qr_code:
        member.generate_qr_code()

    return render(request, "user_portal/qr.html", {"member": member})


def portal_logout(request):
    logout(request)
    return redirect('portal_login')


# ── Body Metrics Views ──────────────────────────────────────────────

@login_required
@active_plan_required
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
@active_plan_required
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
@active_plan_required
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
@active_plan_required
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
@active_plan_required
def portal_workout_detail(request):
    if not hasattr(request.user, 'member'):
        return redirect('portal_login')

    member = request.user.member
    return render(request, "user_portal/workout_detail.html", {"member": member})


@login_required
@active_plan_required
def portal_diet_detail(request):
    if not hasattr(request.user, 'member'):
        return redirect('portal_login')

    member = request.user.member
    return render(request, "user_portal/diet_detail.html", {"member": member})


# ── Trainers View ───────────────────────────────────────────────────

@login_required
@active_plan_required
def portal_trainers(request):
    if not hasattr(request.user, 'member'):
        return redirect('portal_login')

    member = request.user.member
    trainers = Trainer.objects.filter(is_active=True).order_by('name')
    return render(request, "user_portal/trainers.html", {
        "member": member,
        "trainers": trainers
    })


# ── My Sessions View ───────────────────────────────────────────────

@login_required
@active_plan_required
def portal_sessions(request):
    if not hasattr(request.user, 'member'):
        return redirect('portal_login')

    member = request.user.member
    now = datetime.now()
    today = date.today()

    # Auto-complete: mark scheduled sessions whose end time has already passed
    past_scheduled = Session.objects.filter(member=member, status='Scheduled')
    for session in past_scheduled:
        session_end = datetime.combine(session.date, session.start_time) + timedelta(hours=1)
        if now >= session_end:
            session.status = 'Completed'
            session.save(update_fields=['status'])

    # Upcoming = scheduled sessions (today or future)
    upcoming = Session.objects.filter(
        member=member,
        status='Scheduled',
        date__gte=today,
    ).select_related('trainer').order_by('date', 'start_time')

    # Past = completed or cancelled sessions
    past = Session.objects.filter(
        member=member,
        status__in=['Completed', 'Cancelled'],
    ).select_related('trainer').order_by('-date', '-start_time')

    return render(request, "user_portal/sessions.html", {
        "member": member,
        "upcoming": upcoming,
        "past": past,
        "now": now,
    })


@login_required
@active_plan_required
def portal_session_complete(request, pk):
    """Let a member mark their own session as Completed."""
    if not hasattr(request.user, 'member'):
        return redirect('portal_login')

    if request.method == 'POST':
        session = get_object_or_404(Session, pk=pk, member=request.user.member)
        if session.status == 'Scheduled':
            session.status = 'Completed'
            session.save(update_fields=['status'])

    return redirect('portal_sessions')


# ── Book Session View ──────────────────────────────────────────────

@login_required
@active_plan_required
def portal_book_session(request, trainer_pk):
    if not hasattr(request.user, 'member'):
        return redirect('portal_login')

    member = request.user.member
    trainer = get_object_or_404(Trainer, pk=trainer_pk, is_active=True)

    if request.method == 'POST':
        session_date = request.POST.get('date', '')
        session_time = request.POST.get('time', '')

        try:
            parsed_date = datetime.strptime(session_date, '%Y-%m-%d').date()
            parsed_time = datetime.strptime(session_time, '%H:%M').time()
        except ValueError:
            messages.error(request, 'Please enter a valid date and time.')
            return render(request, "user_portal/book_session.html", {
                "member": member, "trainer": trainer,
            })

        if parsed_date < date.today():
            messages.error(request, 'Cannot book a session in the past.')
            return render(request, "user_portal/book_session.html", {
                "member": member, "trainer": trainer,
            })

        session = Session(
            trainer=trainer,
            member=member,
            date=parsed_date,
            start_time=parsed_time,
            status='Scheduled',
        )

        try:
            session.clean()  # double-booking validation
        except ValidationError as e:
            messages.error(request, str(e.message if hasattr(e, 'message') else e.messages[0]))
            return render(request, "user_portal/book_session.html", {
                "member": member, "trainer": trainer,
            })

        session.save()
        messages.success(request, f'Session booked with {trainer.name}!')
        return redirect('portal_sessions')

    return render(request, "user_portal/book_session.html", {
        "member": member,
        "trainer": trainer,
        "today": date.today().isoformat(),
    })


# ── Notifications Views ────────────────────────────────────────────

@login_required
def portal_notifications(request):
    if not hasattr(request.user, 'member'):
        return redirect('portal_login')

    member = request.user.member
    read_ids = set(
        NotificationRead.objects.filter(member=member)
        .values_list('notification_id', flat=True)
    )
    notifications = Notification.objects.all()[:50]

    # Annotate each notification with is_read flag
    notification_list = []
    for n in notifications:
        notification_list.append({
            'notification': n,
            'is_read': n.id in read_ids,
        })

    return render(request, "user_portal/notifications.html", {
        "member": member,
        "notification_list": notification_list,
    })


@login_required
def portal_notifications_read(request):
    """Mark all notifications as read for the current member."""
    if not hasattr(request.user, 'member'):
        return redirect('portal_login')

    if request.method == 'POST':
        member = request.user.member
        all_notifs = Notification.objects.all()
        read_ids = set(
            NotificationRead.objects.filter(member=member)
            .values_list('notification_id', flat=True)
        )
        new_reads = [
            NotificationRead(notification=n, member=member)
            for n in all_notifs if n.id not in read_ids
        ]
        NotificationRead.objects.bulk_create(new_reads, ignore_conflicts=True)

    return redirect('portal_notifications')
