# jobs/forms.py

from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

class CustomUserCreationForm(forms.ModelForm):
    username = forms.CharField(
        max_length=150,
        required=True,
        label="Username",
        widget=forms.TextInput(attrs={'placeholder': 'Enter your username'}),
        help_text=None  # Removes "Required. 150 characters or fewer..." message
    )

    email = forms.EmailField(
        required=True,
        label="Email Address",
        widget=forms.EmailInput(attrs={'placeholder': 'Enter your email'}),
        help_text=None
    )

    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={'placeholder': 'Choose a password'}),
        required=True
    )

    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'password']  # Removed name and password confirmation
        help_texts = {
            'username': None,  # Remove "150 characters or fewer..."
            'password': None,  # Remove default password restrictions
        }

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['preferred_job_title', 'location', 'job_type']
