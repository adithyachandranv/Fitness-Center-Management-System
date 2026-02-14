from django.db import models


class WorkoutPlan(models.Model):
    DIFFICULTY_CHOICES = [
        ('Beginner', 'Beginner'),
        ('Intermediate', 'Intermediate'),
        ('Advanced', 'Advanced'),
    ]

    name = models.CharField(max_length=100)
    description = models.TextField()
    duration_weeks = models.PositiveIntegerField(default=4)
    difficulty = models.CharField(
        max_length=20, choices=DIFFICULTY_CHOICES, default='Beginner'
    )
    exercises = models.TextField(
        help_text="List the exercises and routine details"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.difficulty})"
