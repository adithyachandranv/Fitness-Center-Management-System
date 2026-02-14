from django import forms
from .models import BodyMetrics


class PortalLoginForm(forms.Form):
    phone = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter Phone Number',
            'type': 'tel'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter Password'
        })
    )


class BodyMetricsForm(forms.ModelForm):
    class Meta:
        model = BodyMetrics
        fields = ['date', 'weight', 'height', 'body_fat_percentage',
                  'chest', 'waist', 'hips', 'arms', 'notes']
        widgets = {
            'date': forms.DateInput(attrs={
                'class': 'form-control', 'type': 'date'
            }),
            'weight': forms.NumberInput(attrs={
                'class': 'form-control', 'placeholder': 'kg', 'step': '0.01'
            }),
            'height': forms.NumberInput(attrs={
                'class': 'form-control', 'placeholder': 'cm', 'step': '0.01'
            }),
            'body_fat_percentage': forms.NumberInput(attrs={
                'class': 'form-control', 'placeholder': '%', 'step': '0.1'
            }),
            'chest': forms.NumberInput(attrs={
                'class': 'form-control', 'placeholder': 'cm', 'step': '0.1'
            }),
            'waist': forms.NumberInput(attrs={
                'class': 'form-control', 'placeholder': 'cm', 'step': '0.1'
            }),
            'hips': forms.NumberInput(attrs={
                'class': 'form-control', 'placeholder': 'cm', 'step': '0.1'
            }),
            'arms': forms.NumberInput(attrs={
                'class': 'form-control', 'placeholder': 'cm', 'step': '0.1'
            }),
            'notes': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 3,
                'placeholder': 'Any notes...'
            }),
        }
