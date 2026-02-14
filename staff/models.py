from django.db import models


class Staff(models.Model):
    ROLE_CHOICES = [
        ('Manager', 'Manager'),
        ('Receptionist', 'Receptionist'),
        ('Trainer', 'Trainer'),
        ('Cleaner', 'Cleaner'),
        ('Maintenance', 'Maintenance'),
        ('Other', 'Other'),
    ]

    SHIFT_CHOICES = [
        ('Morning', 'Morning (6 AM – 2 PM)'),
        ('Afternoon', 'Afternoon (2 PM – 10 PM)'),
        ('Night', 'Night (10 PM – 6 AM)'),
        ('Flexible', 'Flexible'),
    ]

    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15, unique=True)
    email = models.EmailField(blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='Other')
    shift = models.CharField(max_length=10, choices=SHIFT_CHOICES, default='Morning')
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    join_date = models.DateField()
    is_active = models.BooleanField(default=True)
    address = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'Staff'
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.role})"
