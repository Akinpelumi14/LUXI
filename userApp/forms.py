from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms
from .models import UserProfile

class SignupForm(UserCreationForm):
    
    class Meta:
        model = User
        fields = [
            "username", 
            "email",
            "first_name",
            "last_name",
            "password1",
            "password2",
        ]

class UserForm(forms.ModelForm):
    
    class Meta:
        model = User
        fields = [
            "username", 
            # "email",
            "first_name",
            "last_name",
        ]
        
        
class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = [
            "gender",
            "passport",
            "country",
            "bio",
            "phone",
            
        ]
    
class AdminProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = [
            "gender",
            "passport",
            "country",
            "bio",
            "phone",
            "role",
        ]
    
