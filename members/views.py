from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.http import FileResponse
from .models import Member
from .forms import MemberForm, EditMemberForm
from membership_plans.models import MembershipPlan
import os
from django.conf import settings


def is_admin(user):
    return user.is_staff


@login_required
@user_passes_test(is_admin)
def member_list(request):
    members = Member.objects.select_related('membership_plan', 'workout_plan', 'diet_plan').all()
    return render(request, "members/member_list.html", {"members": members})


@login_required
@user_passes_test(is_admin)
def add_member(request):
    form = MemberForm(request.POST or None)
    plans = MembershipPlan.objects.filter(is_active=True)
    if form.is_valid():
        form.save()
        return redirect("member_list")
    return render(request, "members/add_member.html", {"form": form, "plans": plans})


@login_required
@user_passes_test(is_admin)
def edit_member(request, pk):
    member = get_object_or_404(Member, pk=pk)
    form = EditMemberForm(request.POST or None, instance=member)

    if form.is_valid():
        form.save()
        return redirect("member_list")

    return render(request, "members/edit_member.html", {"form": form})


@login_required
@user_passes_test(is_admin)
def delete_member(request, pk):
    member = get_object_or_404(Member, pk=pk)
    member.user.delete()
    member.delete()
    return redirect("member_list")


@login_required
@user_passes_test(is_admin)
def view_qr_code(request, pk):
    """Show the member's QR code with download option."""
    member = get_object_or_404(Member, pk=pk)
    # Generate QR code if it doesn't exist
    if not member.qr_code:
        member.generate_qr_code()
    return render(request, "members/view_qr.html", {"member": member})


@login_required
@user_passes_test(is_admin)
def download_qr_code(request, pk):
    """Download the member's QR code as a PNG file."""
    member = get_object_or_404(Member, pk=pk)
    if not member.qr_code:
        member.generate_qr_code()

    filepath = os.path.join(settings.MEDIA_ROOT, str(member.qr_code))
    return FileResponse(
        open(filepath, 'rb'),
        as_attachment=True,
        filename=f"{member.name}_qrcode.png"
    )


# ── Admin: Member Metrics Management ────────────────────────────────

from user_portal.models import BodyMetrics
from user_portal.forms import BodyMetricsForm


@login_required
@user_passes_test(is_admin)
def member_metrics(request, pk):
    """Admin view to see a specific member's body metrics."""
    member = get_object_or_404(Member, pk=pk)
    metrics = BodyMetrics.objects.filter(member=member)
    return render(request, "members/member_metrics.html", {
        "member": member,
        "metrics": metrics
    })


@login_required
@user_passes_test(is_admin)
def member_metrics_edit(request, member_pk, pk):
    """Admin view to edit a specific metrics entry."""
    member = get_object_or_404(Member, pk=member_pk)
    entry = get_object_or_404(BodyMetrics, pk=pk, member=member)

    if request.method == 'POST':
        form = BodyMetricsForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            return redirect('member_metrics', pk=member.pk)
    else:
        form = BodyMetricsForm(instance=entry)

    return render(request, "members/member_metrics_edit.html", {
        "form": form,
        "member": member,
        "entry": entry
    })


@login_required
@user_passes_test(is_admin)
def member_metrics_delete(request, member_pk, pk):
    """Admin view to delete a specific metrics entry."""
    member = get_object_or_404(Member, pk=member_pk)
    entry = get_object_or_404(BodyMetrics, pk=pk, member=member)

    if request.method == 'POST':
        entry.delete()
    return redirect('member_metrics', pk=member.pk)

