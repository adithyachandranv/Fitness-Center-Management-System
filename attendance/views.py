import json
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils import timezone
from .models import Attendance
from members.models import Member


def is_admin(user):
    return user.is_staff


@login_required
@user_passes_test(is_admin)
def attendance_list(request):
    date_filter = request.GET.get('date', '')
    attendances = Attendance.objects.select_related('member').all()
    if date_filter:
        attendances = attendances.filter(date=date_filter)
    return render(request, "attendance/attendance_list.html", {
        "attendances": attendances,
        "date_filter": date_filter,
    })


@login_required
@user_passes_test(is_admin)
def delete_attendance(request, pk):
    record = get_object_or_404(Attendance, pk=pk)
    record.delete()
    return redirect("attendance_list")


@login_required
@user_passes_test(is_admin)
def scan_qr(request):
    """Page with live camera feed for scanning QR codes."""
    return render(request, "attendance/scan_qr.html")


@csrf_exempt
@login_required
@user_passes_test(is_admin)
def process_scan(request):
    """API endpoint: receives scanned member_id, records attendance."""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            member_id = data.get('member_id')
            member = Member.objects.get(pk=member_id)

            # Check if already checked in today
            today = timezone.now().date()
            existing = Attendance.objects.filter(member=member, date=today).first()
            if existing:
                return JsonResponse({
                    'status': 'duplicate',
                    'message': f'{member.name} already checked in today at {existing.check_in_time.strftime("%I:%M %p")}.'
                })

            Attendance.objects.create(member=member)
            return JsonResponse({
                'status': 'success',
                'message': f'Attendance recorded for {member.name}!'
            })
        except Member.DoesNotExist:
            return JsonResponse({
                'status': 'error',
                'message': 'Member not found.'
            })
        except Exception as e:
            return JsonResponse({
                'status': 'error',
                'message': str(e)
            })
    return JsonResponse({'status': 'error', 'message': 'Invalid request.'})
