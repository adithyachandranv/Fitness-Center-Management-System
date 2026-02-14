from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import WorkoutPlan
from .forms import WorkoutPlanForm, AssignPlanForm
from members.models import Member


def is_admin(user):
    return user.is_staff


# ── Admin views ──────────────────────────────────────────────

@login_required
@user_passes_test(is_admin)
def plan_list(request):
    plans = WorkoutPlan.objects.all().order_by('-created_at')
    return render(request, "workouts/plan_list.html", {"plans": plans})


@login_required
@user_passes_test(is_admin)
def add_plan(request):
    form = WorkoutPlanForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("plan_list")
    return render(request, "workouts/add_plan.html", {"form": form})


@login_required
@user_passes_test(is_admin)
def edit_plan(request, pk):
    plan = get_object_or_404(WorkoutPlan, pk=pk)
    form = WorkoutPlanForm(request.POST or None, instance=plan)
    if form.is_valid():
        form.save()
        return redirect("plan_list")
    return render(request, "workouts/edit_plan.html", {"form": form, "plan": plan})


@login_required
@user_passes_test(is_admin)
def delete_plan(request, pk):
    plan = get_object_or_404(WorkoutPlan, pk=pk)
    plan.delete()
    return redirect("plan_list")


@login_required
@user_passes_test(is_admin)
def assign_plan(request, member_id):
    member = get_object_or_404(Member, pk=member_id)
    form = AssignPlanForm(request.POST or None, instance=member)
    if form.is_valid():
        form.save()
        return redirect("member_list")
    return render(request, "workouts/assign_plan.html", {"form": form, "member": member})


# ── Member-facing view ───────────────────────────────────────

@login_required
def my_plan(request):
    try:
        member = Member.objects.get(user=request.user)
    except Member.DoesNotExist:
        member = None

    plan = member.workout_plan if member else None
    return render(request, "workouts/my_plan.html", {"plan": plan, "member": member})
