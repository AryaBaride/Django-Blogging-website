from django import forms
from .models import Blogs
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class BlogForm(forms.ModelForm):
    class Meta:
        model = Blogs
        fields = ['content', 'photo']
        
class UserRegistrationForm(UserCreationForm):
   class Meta:
       model = User
       email = forms.EmailField()
       fields = ("username", "email", "password1", "password2")