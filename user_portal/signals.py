from django.db.models.signals import post_save
from django.dispatch import receiver

from equipment.models import Equipment
from training_sessions.models import Trainer
from membership_plans.models import MembershipPlan
from workouts.models import WorkoutPlan
from nutrition.models import DietPlan
from .models import Notification


@receiver(post_save, sender=Trainer)
def notify_new_trainer(sender, instance, created, **kwargs):
    if created:
        Notification.objects.create(
            notification_type='trainer',
            title=f'New Trainer: {instance.name}',
            message=f'{instance.name} has joined as a {instance.get_specialization_display()} trainer!',
        )


@receiver(post_save, sender=Equipment)
def notify_new_equipment(sender, instance, created, **kwargs):
    if created:
        Notification.objects.create(
            notification_type='equipment',
            title=f'New Equipment: {instance.name}',
            message=f'New {instance.get_category_display()} equipment "{instance.name}" has been added to the gym.',
        )


@receiver(post_save, sender=MembershipPlan)
def notify_new_plan(sender, instance, created, **kwargs):
    if created:
        Notification.objects.create(
            notification_type='plan',
            title=f'New Plan: {instance.name}',
            message=f'A new membership plan "{instance.name}" is now available at ₹{instance.price}!',
        )


@receiver(post_save, sender=WorkoutPlan)
def notify_new_workout(sender, instance, created, **kwargs):
    if created:
        Notification.objects.create(
            notification_type='workout',
            title=f'New Workout Plan: {instance.name}',
            message=f'A new {instance.get_difficulty_display()} workout plan "{instance.name}" has been added!',
        )


@receiver(post_save, sender=DietPlan)
def notify_new_diet(sender, instance, created, **kwargs):
    if created:
        Notification.objects.create(
            notification_type='diet',
            title=f'New Diet Plan: {instance.name}',
            message=f'A new diet plan "{instance.name}" for {instance.get_goal_display()} is now available!',
        )
