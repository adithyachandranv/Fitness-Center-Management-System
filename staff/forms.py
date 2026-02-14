from django import forms
from .models import Staff


class StaffForm(forms.ModelForm):
    class Meta:
        model = Staff
        fields = [
            'name', 'phone', 'email', 'role', 'shift',
            'salary', 'join_date', 'is_active', 'address'
        ]
        widgets = {
            'name': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'Full name'}
            ),
            'phone': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'Phone number'}
            ),
            'email': forms.EmailInput(
                attrs={'class': 'form-control', 'placeholder': 'Email (optional)'}
            ),
            'role': forms.Select(attrs={'class': 'form-select'}),
            'shift': forms.Select(attrs={'class': 'form-select'}),
            'salary': forms.NumberInput(
                attrs={'class': 'form-control', 'placeholder': 'Monthly salary', 'step': '0.01'}
            ),
            'join_date': forms.DateInput(
                format='%Y-%m-%d',
                attrs={'type': 'date', 'class': 'form-control'}
            ),
            'is_active': forms.CheckboxInput(
                attrs={'class': 'form-check-input'}
            ),
            'address': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Address (optional)'}
            ),
        }
