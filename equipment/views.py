from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Equipment
from .forms import EquipmentForm


def is_admin(user):
    return user.is_staff


@login_required
@user_passes_test(is_admin)
def equipment_list(request):
    equipment = Equipment.objects.all()
    return render(request, "equipment/equipment_list.html", {"equipment": equipment})


@login_required
@user_passes_test(is_admin)
def add_equipment(request):
    form = EquipmentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("equipment_list")
    return render(request, "equipment/add_equipment.html", {"form": form})


@login_required
@user_passes_test(is_admin)
def edit_equipment(request, pk):
    item = get_object_or_404(Equipment, pk=pk)
    form = EquipmentForm(request.POST or None, instance=item)
    if form.is_valid():
        form.save()
        return redirect("equipment_list")
    return render(request, "equipment/edit_equipment.html", {"form": form})


@login_required
@user_passes_test(is_admin)
def delete_equipment(request, pk):
    item = get_object_or_404(Equipment, pk=pk)
    item.delete()
    return redirect("equipment_list")
