from django.db import models
from django.contrib.auth.models import User
from datetime import date, timedelta
import qrcode
import os
from django.conf import settings


class Member(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15, unique=True)
    join_date = models.DateField(auto_now_add=True)
    expiry_date = models.DateField()
    membership_plan = models.ForeignKey(
        'membership_plans.MembershipPlan',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='members'
    )
    amount_paid = models.DecimalField(
        max_digits=10, decimal_places=2, default=0
    )
    workout_plan = models.ForeignKey(
        'workouts.WorkoutPlan',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='members'
    )
    diet_plan = models.ForeignKey(
        'nutrition.DietPlan',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='members'
    )
    qr_code = models.ImageField(upload_to='qrcodes/', blank=True, null=True)

    def is_active(self):
        return self.expiry_date >= date.today()

    def generate_qr_code(self):
        """Generate a QR code containing the member's ID."""
        qr_dir = os.path.join(settings.MEDIA_ROOT, 'qrcodes')
        os.makedirs(qr_dir, exist_ok=True)

        filename = f"member_{self.pk}.png"
        filepath = os.path.join(qr_dir, filename)

        # QR data is the member's primary key
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(str(self.pk))
        qr.make(fit=True)

        img = qr.make_image(fill_color="black", back_color="white")
        img.save(filepath)

        self.qr_code = f"qrcodes/{filename}"
        self.save(update_fields=['qr_code'])

    def __str__(self):
        return f"{self.name} ({self.phone})"
