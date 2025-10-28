from django.urls import path, include
from django.contrib.auth.views import LogoutView
from . import views

app_name = "main"

urlpatterns = [
    path("", views.login_view, name="login"),
    path("signup/", views.signup_view, name="signup"),
    path("logout/", LogoutView.as_view(next_page="main:login"), name="logout"),
    path("home/", views.home, name="home"),
    path("patient/", include("patient.urls", namespace="patient")),
]
