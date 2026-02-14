from django.db import models
from members.models import Member


class Attendance(models.Model):
    member = models.ForeignKey(
        Member, on_delete=models.CASCADE, related_name='attendances'
    )
    date = models.DateField(auto_now_add=True)
    check_in_time = models.TimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date', '-check_in_time']

    def __str__(self):
        return f"{self.member.name} – {self.date} at {self.check_in_time}"
