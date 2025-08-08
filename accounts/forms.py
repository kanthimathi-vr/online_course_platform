from django import forms
from django.contrib.auth.models import User

ROLE_CHOICES = (
    ('student', 'Student'),
    ('instructor', 'Instructor'),
)

class UserRegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    role = forms.ChoiceField(choices=ROLE_CHOICES, widget=forms.RadioSelect)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'role']
