from django import forms
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from .models import ContactUs

class RegisterForm(forms.Form):
    username = forms.CharField(label='username', max_length=50, widget=forms.TextInput(attrs={'class':'input100', 'placeholder':'Username'}))
    email = forms.CharField(label='email', max_length=50, widget=forms.EmailInput(attrs={'class':'input100', 'placeholder':'Email'}))
    password1 = forms.CharField(label='password1', max_length=100, widget=forms.TextInput(attrs={'class':'input100', 'placeholder':'Enter password'}))
    password2 = forms.CharField(label='password2', max_length=100, widget=forms.TextInput(attrs={'class':'input100', 'placeholder':'Repeat password'}))

    def clean_password(self):
        password1 = self.cleaned_data['password1']
        password2 = self.cleaned_data['password2']
        if password1 != password2:
            raise ValidationError('passwords is not same')
        else:
            return self.cleaned_data['password1']

    def clean_username(self):
        username = self.cleaned_data['username']
        if User.objects.filter(username=username).exists():
            raise ValidationError('This username is already exist')
        else:
            return self.cleaned_data['username']

class LoginForm(forms.Form):
    username = forms.CharField(label='username', max_length=50, widget=forms.TextInput(attrs={'class':'input100', 'placeholder':'Username'}))
    password = forms.CharField(label='password', max_length=50, widget=forms.PasswordInput(attrs={'class':'input100', 'placeholder':'Password'}))

    def clean_password(self):
        username = self.cleaned_data['username']
        password = self.cleaned_data['password']
        user = authenticate(username=username, password=password)
        if user is not None:
            return self.cleaned_data['password']
        else:
            raise ValidationError('username or password is incorrect', code='incorrect')

class UserEditForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'username']


class ContactUsForm(forms.ModelForm):
    class Meta:
        model = ContactUs
        fields = ['name','email','subject','body']

        widgets ={
            'name':forms.TextInput(attrs={'placeholder':'Enter name'}),
            'email':forms.EmailInput(attrs={'placeholder':'Enter email'}),
            'subject':forms.TextInput(attrs={'placeholder':'Enter subject'}),
            'body':forms.Textarea(attrs={'placeholder':'Enter message'}),
        }