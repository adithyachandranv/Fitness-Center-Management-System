from django.db import models
from django.core.exceptions import ValidationError
from members.models import Member


class Trainer(models.Model):
    SPECIALIZATION_CHOICES = [
        ('Strength', 'Strength Training'),
        ('Cardio', 'Cardio'),
        ('Yoga', 'Yoga'),
        ('CrossFit', 'CrossFit'),
        ('Personal', 'Personal Training'),
        ('Group', 'Group Fitness'),
    ]

    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15, unique=True)
    specialization = models.CharField(
        max_length=20, choices=SPECIALIZATION_CHOICES, default='Personal'
    )
    photo = models.ImageField(upload_to='trainers/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.specialization})"


class Session(models.Model):
    STATUS_CHOICES = [
        ('Scheduled', 'Scheduled'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]

    trainer = models.ForeignKey(
        Trainer, on_delete=models.CASCADE, related_name='sessions'
    )
    member = models.ForeignKey(
        Member, on_delete=models.CASCADE, related_name='sessions'
    )
    date = models.DateField()
    start_time = models.TimeField()
    status = models.CharField(
        max_length=10, choices=STATUS_CHOICES, default='Scheduled'
    )
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date', '-start_time']

    def __str__(self):
        return f"{self.trainer.name} → {self.member.name} on {self.date} at {self.start_time}"

    @property
    def end_time(self):
        """Session is always 1 hour long."""
        from datetime import timedelta, datetime
        start_dt = datetime.combine(self.date, self.start_time)
        end_dt = start_dt + timedelta(hours=1)
        return end_dt.time()

    @property
    def formatted_start_time(self):
        return self.start_time.strftime('%I:%M %p')

    @property
    def formatted_end_time(self):
        return self.end_time.strftime('%I:%M %p')

    def clean(self):
        """Prevent double-booking: a trainer can only have one session at a time."""
        from datetime import timedelta, datetime

        if not self.date or not self.start_time or not self.trainer_id:
            return

        start_dt = datetime.combine(self.date, self.start_time)
        end_dt = start_dt + timedelta(hours=1)

        overlapping = Session.objects.filter(
            trainer=self.trainer,
            date=self.date,
            status__in=['Scheduled', 'Completed'],
        ).exclude(pk=self.pk)

        for existing in overlapping:
            ex_start = datetime.combine(existing.date, existing.start_time)
            ex_end = ex_start + timedelta(hours=1)
            if start_dt < ex_end and end_dt > ex_start:
                raise ValidationError(
                    f"{self.trainer.name} already has a session from "
                    f"{existing.start_time.strftime('%I:%M %p')} to "
                    f"{ex_end.time().strftime('%I:%M %p')} on {self.date}."
                )
