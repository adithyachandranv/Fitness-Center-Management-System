from django import forms
from django.contrib.auth.models import User
from .models import Member
from membership_plans.models import MembershipPlan
from datetime import date
from dateutil.relativedelta import relativedelta


class MemberForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(
        attrs={'class': 'form-control'}
    ), required=True)
    membership_plan = forms.ModelChoiceField(
        queryset=MembershipPlan.objects.filter(is_active=True),
        widget=forms.Select(attrs={'class': 'form-select', 'id': 'id_membership_plan'}),
        required=True,
        empty_label='-- Select a Plan --'
    )

    class Meta:
        model = Member
        fields = ['name', 'phone']
        widgets = {
            'name': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'Full name'}
            ),
            'phone': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter phone number'
                }
            ),
        }

    def clean_phone(self):
        phone = self.cleaned_data['phone']
        if not phone.isdigit():
            raise forms.ValidationError(
                "Phone number must contain only digits")
        if len(phone) != 10:
            raise forms.ValidationError("Phone number must be 10 digits")
        if Member.objects.filter(phone=phone).exists():
            raise forms.ValidationError("Phone number already registered")
        return phone

    def save(self, commit=True):
        phone = self.cleaned_data['phone']
        password = self.cleaned_data['password']
        plan = self.cleaned_data['membership_plan']

        username = f"user_{phone}"

        user = User.objects.create_user(
            username=username,
            password=password
        )

        member = super().save(commit=False)
        member.user = user
        member.membership_plan = plan
        member.amount_paid = plan.price
        # Auto-calculate expiry_date from today + plan duration
        member.expiry_date = date.today() + relativedelta(months=plan.duration_months)

        if commit:
            member.save()
            member.generate_qr_code()
        return member


class EditMemberForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Leave blank to keep current password'
        }),
        required=False,
        label="Change Password"
    )
    membership_plan = forms.ModelChoiceField(
        queryset=MembershipPlan.objects.filter(is_active=True),
        widget=forms.Select(attrs={'class': 'form-select', 'id': 'id_membership_plan'}),
        required=False,
        empty_label='-- Select a Plan --'
    )

    class Meta:
        model = Member
        fields = ['name', 'phone']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.NumberInput(
                attrs={'class': 'form-control'}
            ),
        }

    def __init__(self, *args, **kwargs):
        self.instance = kwargs.get('instance')
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.membership_plan_id:
            self.fields['membership_plan'].initial = self.instance.membership_plan

    def clean_phone(self):
        phone = self.cleaned_data['phone']
        if Member.objects.filter(phone=phone).exclude(id=self.instance.id).exists():
            raise forms.ValidationError("Phone number already registered")
        return phone

    def save(self, commit=True):
        member = super().save(commit=False)
        plan = self.cleaned_data.get('membership_plan')
        password = self.cleaned_data.get('password')

        if plan:
            member.membership_plan = plan
            member.amount_paid = plan.price
            member.expiry_date = date.today() + relativedelta(months=plan.duration_months)

        if commit:
            member.save()
            # Update password if provided
            if password:
                user = member.user
                user.set_password(password)
                user.save()
        return member

