from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Staff
from .forms import StaffForm


def is_admin(user):
    return user.is_staff


@login_required
@user_passes_test(is_admin)
def staff_list(request):
    staff = Staff.objects.all()
    return render(request, "staff/staff_list.html", {"staff": staff})


@login_required
@user_passes_test(is_admin)
def add_staff(request):
    form = StaffForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("staff_list")
    return render(request, "staff/add_staff.html", {"form": form})


@login_required
@user_passes_test(is_admin)
def edit_staff(request, pk):
    person = get_object_or_404(Staff, pk=pk)
    form = StaffForm(request.POST or None, instance=person)
    if form.is_valid():
        form.save()
        return redirect("staff_list")
    return render(request, "staff/edit_staff.html", {"form": form, "person": person})


@login_required
@user_passes_test(is_admin)
def delete_staff(request, pk):
    person = get_object_or_404(Staff, pk=pk)
    person.delete()
    return redirect("staff_list")
