from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .forms import LoginForm, UserEditForm, RegisterForm, ContactUsForm
from django.core.exceptions import ValidationError

def register_page(request):
    if request.user.is_authenticated:
        return redirect("home:main")
    if request.method == "POST":
        form = RegisterForm(data=request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password1 = form.cleaned_data['password1']
            password2 = form.cleaned_data['password2']
            user = User.objects.create_user(username=username, email=email, password=password1)
            login(request, user)
            return redirect("home:main")
    else:
        form = RegisterForm()
    return render(request, "accounts/register.html", {'form':form})

    # context = {'error': []}
    # if request.method == "POST":
    #     username = request.POST.get('username')
    #     email = request.POST.get('email')
    #     pass1 = request.POST.get('pass1')
    #     pass2 = request.POST.get('pass2')
    #     if User.objects.filter(username=username).exists():
    #         context['error'] = "This Username is alrady exists"
    #         return render(request, "accounts/register.html", context)
    #     if pass1 != pass2:
    #         context['error'] = "password is not same"
    #         return render(request, "accounts/register.html", context)
    #     else:
    #         User.objects.create_user(username=username, email=email, password=pass1)
    # return render(request, "accounts/register.html", context)

def login_page(request):
    if request.user.is_authenticated:
        return redirect("home:main")
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            user = User.objects.get(username=form.cleaned_data['username'])
            login(request, user)
            return redirect('home:main')
    else:
        form = LoginForm()
    return render(request, "accounts/login.html", {'form':form})

    # context = {'error':[]}
    # if request.user.is_authenticated:
    #     return redirect("home:main")
    # if request.method == "POST":
    #     username = request.POST.get('username')
    #     password = request.POST.get('pass')
    #     user = authenticate(username=username, password=password)
    #     if user is not None:
    #         login(request, user)
    #         return redirect("home:main")
    #     else:
    #         context['error'] = "user and password is not match"
    #         return render(request, "accounts/login.html", context)
    # return render(request, "accounts/login.html", context)

def user_logout(request):
    logout(request)
    return redirect('accounts:login')

def edit_profile(request):
    form = UserEditForm(instance=request.user)
    if request.method == "POST":
        form = UserEditForm(data=request.POST, instance=request.user)
        if form.is_valid():
            form.save()
    return render(request, 'accounts/edit.html', {'form':form})

def contactus(request):
    form = ContactUsForm()
    if request.method == "POST":
        form = ContactUsForm(data=request.POST)
        if form.is_valid():
            form.save()
    return render(request, 'accounts/contact.html', {'form':form})
