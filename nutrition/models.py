from django.db import models


class DietPlan(models.Model):
    GOAL_CHOICES = [
        ('Weight Loss', 'Weight Loss'),
        ('Muscle Gain', 'Muscle Gain'),
        ('Maintenance', 'Maintenance'),
        ('General Health', 'General Health'),
    ]

    name = models.CharField(max_length=100)
    description = models.TextField()
    goal = models.CharField(max_length=20, choices=GOAL_CHOICES, default='General Health')
    calories_per_day = models.PositiveIntegerField(
        help_text="Recommended daily calorie intake"
    )
    meal_plan = models.TextField(
        help_text="Detailed meal plan (breakfast, lunch, dinner, snacks)"
    )
    foods_to_avoid = models.TextField(blank=True, help_text="Foods to avoid")
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.goal})"
