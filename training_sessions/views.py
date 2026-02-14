from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.exceptions import ValidationError
from .models import Trainer, Session
from .forms import TrainerForm, SessionForm


def is_admin(user):
    return user.is_staff


# ── Trainer views ────────────────────────────────────────────

@login_required
@user_passes_test(is_admin)
def trainer_list(request):
    trainers = Trainer.objects.all().order_by('name')
    return render(request, "training_sessions/trainer_list.html", {"trainers": trainers})


@login_required
@user_passes_test(is_admin)
def add_trainer(request):
    form = TrainerForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect("trainer_list")
    return render(request, "training_sessions/add_trainer.html", {"form": form})


@login_required
@user_passes_test(is_admin)
def edit_trainer(request, pk):
    trainer = get_object_or_404(Trainer, pk=pk)
    form = TrainerForm(request.POST or None, request.FILES or None, instance=trainer)
    if form.is_valid():
        form.save()
        return redirect("trainer_list")
    return render(request, "training_sessions/edit_trainer.html", {"form": form, "trainer": trainer})


@login_required
@user_passes_test(is_admin)
def delete_trainer(request, pk):
    trainer = get_object_or_404(Trainer, pk=pk)
    trainer.delete()
    return redirect("trainer_list")


# ── Session views ────────────────────────────────────────────

@login_required
@user_passes_test(is_admin)
def session_list(request):
    sessions = Session.objects.select_related('trainer', 'member').all()
    return render(request, "training_sessions/session_list.html", {"sessions": sessions})


@login_required
@user_passes_test(is_admin)
def add_session(request):
    form = SessionForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        session = form.save(commit=False)
        try:
            session.full_clean()  # triggers the double-booking check
            session.save()
            return redirect("session_list")
        except Exception as e:
            form.add_error(None, e.message_dict.get('__all__', e.messages))
    return render(request, "training_sessions/add_session.html", {"form": form})


@login_required
@user_passes_test(is_admin)
def edit_session(request, pk):
    session = get_object_or_404(Session, pk=pk)
    form = SessionForm(request.POST or None, instance=session)
    if request.method == 'POST' and form.is_valid():
        session = form.save(commit=False)
        try:
            session.full_clean()
            session.save()
            return redirect("session_list")
        except Exception as e:
            form.add_error(None, e.message_dict.get('__all__', e.messages))
    return render(request, "training_sessions/edit_session.html", {"form": form, "session": session})


@login_required
@user_passes_test(is_admin)
def delete_session(request, pk):
    session = get_object_or_404(Session, pk=pk)
    session.delete()
    return redirect("session_list")
