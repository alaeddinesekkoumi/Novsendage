from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.forms import ModelForm
from .models import Hopp  

# Formulaire pour créer une instance de Hopp
class CreateHoppForm(ModelForm):
    class Meta:
        model = Hopp  
        fields = ['question', 'option_one', 'option_two', 'option_three', 'question_type']  
        widgets = {
            'question': forms.Textarea(attrs={'rows': 3}), 
        }


# Formulaire d'enregistrement d'un nouvel utilisateur
class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        label="Adresse e-mail",
        
    )  

    username = forms.CharField(
        label="Nom d'utilisateur",
       
    )

    password1 = forms.CharField(
        label="Mot de passe",
        widget=forms.PasswordInput,
       
    )

    password2 = forms.CharField(
        label="Confirmer le mot de passe",
        widget=forms.PasswordInput,
       
    )

    class Meta:
        model = User 
        fields = ['username', 'email', 'password1', 'password2']  


class InvitationForm(forms.Form):
    email = forms.EmailField(label="Adresse e-mail de l'invité")
