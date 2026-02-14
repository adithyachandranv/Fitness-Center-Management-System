from django import forms
from .models import MembershipPlan


class MembershipPlanForm(forms.ModelForm):
    class Meta:
        model = MembershipPlan
        fields = ['name', 'duration_months', 'price', 'is_active']
        widgets = {
            'name': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'Plan name'}
            ),
            'duration_months': forms.NumberInput(
                attrs={'class': 'form-control', 'placeholder': 'Duration in months'}
            ),
            'price': forms.NumberInput(
                attrs={'class': 'form-control', 'placeholder': 'Price (₹)', 'step': '0.01'}
            ),
            'is_active': forms.CheckboxInput(
                attrs={'class': 'form-check-input'}
            ),
        }
