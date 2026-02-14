from django import forms
from .models import Trainer, Session


class TrainerForm(forms.ModelForm):
    class Meta:
        model = Trainer
        fields = ['name', 'phone', 'specialization', 'photo', 'is_active']
        widgets = {
            'name': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'Trainer name'}
            ),
            'phone': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'Phone number'}
            ),
            'specialization': forms.Select(
                attrs={'class': 'form-select'}
            ),
            'photo': forms.ClearableFileInput(
                attrs={'class': 'form-control'}
            ),
            'is_active': forms.CheckboxInput(
                attrs={'class': 'form-check-input'}
            ),
        }


class SessionForm(forms.ModelForm):
    class Meta:
        model = Session
        fields = ['trainer', 'member', 'date', 'start_time', 'status', 'notes']
        widgets = {
            'trainer': forms.Select(attrs={'class': 'form-select'}),
            'member': forms.Select(attrs={'class': 'form-select'}),
            'date': forms.DateInput(
                format='%Y-%m-%d',
                attrs={'type': 'date', 'class': 'form-control'}
            ),
            'start_time': forms.TimeInput(
                format='%H:%M',
                attrs={'type': 'time', 'class': 'form-control'}
            ),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'notes': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Optional notes'}
            ),
        }
