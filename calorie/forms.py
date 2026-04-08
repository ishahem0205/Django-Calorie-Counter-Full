from django import forms 
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import *


class SignupForm(UserCreationForm):
    class Meta:
        model= User
        fields=['username','email','password1','password2']

class LoginForm(AuthenticationForm):
    pass


class ProfileForm(forms.ModelForm):
    class Meta:
        model=ProfileModel
        fields="__all__"
        exclude= ['user','bmr']

class CalorieForm(forms.ModelForm):
    class Meta:
        model=CalorieConsumption
        fields="__all__"
        exclude= ['user', 'date']
