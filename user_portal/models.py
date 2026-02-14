from django.db import models
from members.models import Member


class BodyMetrics(models.Model):
    member = models.ForeignKey(
        Member, on_delete=models.CASCADE, related_name='body_metrics'
    )
    date = models.DateField()
    weight = models.DecimalField(
        max_digits=5, decimal_places=2, null=True, blank=True,
        help_text="Weight in kg"
    )
    height = models.DecimalField(
        max_digits=5, decimal_places=2, null=True, blank=True,
        help_text="Height in cm"
    )
    body_fat_percentage = models.DecimalField(
        max_digits=4, decimal_places=1, null=True, blank=True,
        help_text="Body fat %"
    )
    chest = models.DecimalField(
        max_digits=5, decimal_places=1, null=True, blank=True,
        help_text="Chest measurement in cm"
    )
    waist = models.DecimalField(
        max_digits=5, decimal_places=1, null=True, blank=True,
        help_text="Waist measurement in cm"
    )
    hips = models.DecimalField(
        max_digits=5, decimal_places=1, null=True, blank=True,
        help_text="Hips measurement in cm"
    )
    arms = models.DecimalField(
        max_digits=5, decimal_places=1, null=True, blank=True,
        help_text="Arms measurement in cm"
    )
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ['-date']
        verbose_name_plural = "Body Metrics"

    def __str__(self):
        return f"{self.member.name} - {self.date}"
