from django import forms
from .models import DietPlan
from members.models import Member


class DietPlanForm(forms.ModelForm):
    class Meta:
        model = DietPlan
        fields = [
            'name', 'description', 'goal', 'calories_per_day',
            'meal_plan', 'foods_to_avoid', 'notes'
        ]
        widgets = {
            'name': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'Plan name'}
            ),
            'description': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'What does this diet plan cover?'}
            ),
            'goal': forms.Select(
                attrs={'class': 'form-select'}
            ),
            'calories_per_day': forms.NumberInput(
                attrs={'class': 'form-control', 'min': '500', 'placeholder': 'e.g. 2000'}
            ),
            'meal_plan': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Breakfast, Lunch, Dinner, Snacks...'}
            ),
            'foods_to_avoid': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Optional — list foods to avoid'}
            ),
            'notes': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Optional notes'}
            ),
        }


class AssignDietForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = ['diet_plan']
        widgets = {
            'diet_plan': forms.Select(
                attrs={'class': 'form-select'}
            ),
        }
        labels = {
            'diet_plan': 'Select Diet Plan',
        }
