from django.contrib.auth.forms import UserCreationsForm, AuthenticationForm
from django.contrib.auth.models import User


from django import forms
django.forms.widgets import PasswordInput, Textinput

class CreateUserForms(UserCreationForm):

    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']

class Loginform(AuthenticationFotm):
    username = fore