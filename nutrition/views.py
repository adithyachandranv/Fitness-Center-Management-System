from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import DietPlan
from .forms import DietPlanForm, AssignDietForm
from members.models import Member


def is_admin(user):
    return user.is_staff


# ── Admin views ──────────────────────────────────────────────

@login_required
@user_passes_test(is_admin)
def diet_list(request):
    plans = DietPlan.objects.all().order_by('-created_at')
    return render(request, "nutrition/diet_list.html", {"plans": plans})


@login_required
@user_passes_test(is_admin)
def add_diet(request):
    form = DietPlanForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("diet_list")
    return render(request, "nutrition/add_diet.html", {"form": form})


@login_required
@user_passes_test(is_admin)
def edit_diet(request, pk):
    plan = get_object_or_404(DietPlan, pk=pk)
    form = DietPlanForm(request.POST or None, instance=plan)
    if form.is_valid():
        form.save()
        return redirect("diet_list")
    return render(request, "nutrition/edit_diet.html", {"form": form, "plan": plan})


@login_required
@user_passes_test(is_admin)
def delete_diet(request, pk):
    plan = get_object_or_404(DietPlan, pk=pk)
    plan.delete()
    return redirect("diet_list")


@login_required
@user_passes_test(is_admin)
def assign_diet(request, member_id):
    member = get_object_or_404(Member, pk=member_id)
    form = AssignDietForm(request.POST or None, instance=member)
    if form.is_valid():
        form.save()
        return redirect("member_list")
    return render(request, "nutrition/assign_diet.html", {"form": form, "member": member})


# ── Member-facing view ───────────────────────────────────────

@login_required
def my_diet(request):
    try:
        member = Member.objects.get(user=request.user)
    except Member.DoesNotExist:
        member = None

    plan = member.diet_plan if member else None
    return render(request, "nutrition/my_diet.html", {"plan": plan, "member": member})
