from django import forms
from .models import WorkoutPlan
from members.models import Member


class WorkoutPlanForm(forms.ModelForm):
    class Meta:
        model = WorkoutPlan
        fields = ['name', 'description', 'duration_weeks', 'difficulty', 'exercises']
        widgets = {
            'name': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'Plan name'}
            ),
            'description': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'What does this plan cover?'}
            ),
            'duration_weeks': forms.NumberInput(
                attrs={'class': 'form-control', 'min': '1'}
            ),
            'difficulty': forms.Select(
                attrs={'class': 'form-select'}
            ),
            'exercises': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'List exercises and routine details'}
            ),
        }


class AssignPlanForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = ['workout_plan']
        widgets = {
            'workout_plan': forms.Select(
                attrs={'class': 'form-select'}
            ),
        }
        labels = {
            'workout_plan': 'Select Workout Plan',
        }
