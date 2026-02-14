from .models import Notification, NotificationRead


def notification_count(request):
    """Add unread notification count and plan status to all portal templates."""
    if request.user.is_authenticated and hasattr(request.user, 'member'):
        member = request.user.member
        read_ids = NotificationRead.objects.filter(
            member=member
        ).values_list('notification_id', flat=True)
        unread = Notification.objects.exclude(id__in=read_ids).count()
        active = bool(member.membership_plan and member.is_active())
        return {
            'unread_notification_count': unread,
            'has_active_plan': active,
        }
    return {'unread_notification_count': 0, 'has_active_plan': False}
