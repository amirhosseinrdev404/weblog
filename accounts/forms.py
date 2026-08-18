from django import forms
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.core.exceptions import ValidationError
from .models import ContectUs

class RegisterForm(forms.Form):
    username = forms.CharField(label="Username", max_length=100, widget=forms.TextInput(attrs={'class':'input100', 'placeholder':'Username'}))
    email = forms.EmailField(label="Email", max_length=100, widget=forms.EmailInput(attrs={'class':'input100', 'placeholder':'Email'}))
    password1 = forms.CharField(label="Password1", max_length=100, widget=forms.TextInput(attrs={'class':'input100', 'placeholder':'Password1'}))
    password2 = forms.CharField(label="Password2", max_length=100, widget=forms.TextInput(attrs={'class':'input100', 'placeholder':'Password2'}))

    def clean_password(self):
        password1 = self.cleaned_data['password1']
        password2 = self.cleaned_data['password2']
        if password1 != password2:
            raise ValidationError("password is not same")
        else:
            self.cleaned_data['password1']
    def clean_username(self):
        username = self.cleaned_data['username']
        if User.objects.filter(username=username).exists():
            raise ValidationError("username is already exist")
        else:
            return self.cleaned_data['username']

class LoginForm(forms.Form):
    username = forms.CharField(label="Username", max_length=100, widget=forms.TextInput(attrs={'class':'input100', 'placeholder':'Username'}))
    password = forms.CharField(label="Password", max_length=100, widget=forms.PasswordInput(attrs={'class':'input100', 'placeholder':'Password'}))

    def clean_password(self):
        username = self.cleaned_data['username']
        password = self.cleaned_data['password']
        user = authenticate(username=username, password=password)
        if user is not None:
            return self.cleaned_data['password']
        else:
            raise ValidationError("Username or Password is incorrect", code='incorrect')

class UserEditForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email', 'username')

class ContactUsForm(forms.ModelForm):
    class Meta:
        model = ContectUs
        fields = ('name','email','subject','body')

        widgets = {
            'name': forms.TextInput(attrs={'placeholder':'Your Name'}),
            'email': forms.EmailInput(attrs={'placeholder':'Your Email'}),
            'subject': forms.TextInput(attrs={'placeholder':'Your Subject'}),
            'body': forms.Textarea(attrs={'placeholder':'Your Massage'}),
        }