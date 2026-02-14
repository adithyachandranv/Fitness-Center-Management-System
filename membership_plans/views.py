from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import MembershipPlan
from .forms import MembershipPlanForm


def is_admin(user):
    return user.is_staff


@login_required
@user_passes_test(is_admin)
def plan_list(request):
    plans = MembershipPlan.objects.all()
    return render(request, "membership_plans/plan_list.html", {"plans": plans})


@login_required
@user_passes_test(is_admin)
def add_plan(request):
    form = MembershipPlanForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("membership_plan_list")
    return render(request, "membership_plans/add_plan.html", {"form": form})


@login_required
@user_passes_test(is_admin)
def edit_plan(request, pk):
    plan = get_object_or_404(MembershipPlan, pk=pk)
    form = MembershipPlanForm(request.POST or None, instance=plan)
    if form.is_valid():
        form.save()
        return redirect("membership_plan_list")
    return render(request, "membership_plans/edit_plan.html", {"form": form, "plan": plan})


@login_required
@user_passes_test(is_admin)
def delete_plan(request, pk):
    plan = get_object_or_404(MembershipPlan, pk=pk)
    plan.delete()
    return redirect("membership_plan_list")
