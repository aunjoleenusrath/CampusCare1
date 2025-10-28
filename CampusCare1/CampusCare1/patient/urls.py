from django.urls import path
from . import views

app_name = "patient"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("appointments/", views.appointments, name="appointments"),
    path("appointments/book/", views.book_appointment, name="book_appointment"),
    path("products/", views.products, name="products"),
    path("buy/<int:pk>/", views.buy, name="buy"),
    path("orders/", views.orders, name="orders"),
    path("ambulance/", views.ambulance, name="ambulance"),
    path("documents/", views.documents, name="documents"),
    path("health/", views.health, name="health"),
]
