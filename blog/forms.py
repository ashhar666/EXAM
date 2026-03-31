from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import login, UserProfile, Blog

class dateinput(forms.DateInput):
    input_type = 'date'

class timeinput(forms.TimeInput):
    input_type = 'time'


class logindata(UserCreationForm):
    username = forms.CharField()
    password1 = forms.CharField(label='Password', widget=forms.PasswordInput)
    password2 = forms.CharField(label='Confirm Password', widget=forms.PasswordInput)

    class Meta:
        model = login
        fields = ('username', 'password1', 'password2')

class userdata(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ('name', 'email', 'place')

class BlogForm(forms.ModelForm):
    date = forms.DateField(widget=dateinput)
    class Meta:
        model = Blog
        fields = ('title', 'content', 'image', 'date')