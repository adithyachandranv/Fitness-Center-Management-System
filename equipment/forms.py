from django import forms
from .models import Equipment


class EquipmentForm(forms.ModelForm):
    class Meta:
        model = Equipment
        fields = [
            'name', 'category', 'quantity', 'condition',
            'purchase_date', 'last_maintenance_date', 'notes'
        ]
        widgets = {
            'name': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'Enter equipment name'}
            ),
            'category': forms.Select(
                attrs={'class': 'form-select'}
            ),
            'quantity': forms.NumberInput(
                attrs={'class': 'form-control', 'min': '1'}
            ),
            'condition': forms.Select(
                attrs={'class': 'form-select'}
            ),
            'purchase_date': forms.DateInput(
                attrs={'type': 'date', 'class': 'form-control'}
            ),
            'last_maintenance_date': forms.DateInput(
                attrs={'type': 'date', 'class': 'form-control'}
            ),
            'notes': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Optional notes'}
            ),
        }
