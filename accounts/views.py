from django.shortcuts import render, redirect
from django.views.generic import View
from .forms import RegisterForm, LoginForm, UserEditForm, ContactUsForm
from django.contrib.auth.models import User
from .models import Profile
from django.contrib.auth import login, logout, authenticate

class RegisterView(View):
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('home:main')
        form = RegisterForm()
        return render(request, 'accounts/register.html', {'form':form})

    def post(self, request):
        form = RegisterForm(data=request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password1 = form.cleaned_data['password1']
            user = User.objects.create_user(username=username, email=email, password=password1)
            login(request, user)
            return redirect('home:main')

class LoginView(View):
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('home:main')
        form = LoginForm()
        return render(request, 'accounts/login.html', {'form':form})

    def post(self, request):
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = User.objects.get(username=form.cleaned_data['username'])
            login(request, user)
            return redirect('home:main')

class LogoutView(View):
    def get(self, request):
        logout(request)
        return redirect('accounts:login')

class UserEditView(View):
    def get(self, request):
        form = UserEditForm(instance=request.user)
        return render(request, 'accounts/edit.html', {'form':form})

    def post(self, request):
        form = UserEditForm(data=request.POST, instance=request.user)
        if form.is_valid():
            form.save()
        return render(request, 'accounts/edit.html', {'form':form})

class ContactUsView(View):
    def get(self, request):
        form = ContactUsForm()
        return render(request, 'accounts/contactus.html', {'form':form})
    def post(self, request):
        form = ContactUsForm(data=request.POST)
        if form.is_valid():
            form.save()
        return render(request, 'accounts/contactus.html', {'form':form})