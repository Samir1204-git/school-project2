from django import forms
from .models import Member, Contact, User
from django.contrib.auth.forms import UserCreationForm


class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = ["name", "phone", "flat"]


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ["name", "email", "message"]


class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]