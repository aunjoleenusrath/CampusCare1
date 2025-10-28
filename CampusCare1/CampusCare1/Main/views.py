from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .forms import LoginForm, SignupForm

def login_view(request):
    if request.user.is_authenticated:
        return redirect("main:home")

    form = LoginForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        username = form.cleaned_data["username"]
        password = form.cleaned_data["password"]
        role = form.cleaned_data["role"]

        user = authenticate(request, username=username, password=password)
        if user is not None:
            if hasattr(user, "profile") and user.profile.role == role:
                login(request, user)
                messages.success(request, f"Welcome back, {user.first_name or user.username}!")
                return redirect("main:home")
            else:
                messages.error(request, "This account does not match the selected role.")
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, "login.html", {"form": form})


def signup_view(request):
    if request.user.is_authenticated:
        return redirect("main:home")

    form = SignupForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Account created successfully. Welcome aboard!")
        return redirect("main:home")
    return render(request, "signup.html", {"form": form})


@login_required(login_url="main:login")
def home(request):
    return render(request, "home.html", {"role": request.user.profile.role})
