from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Appointment, Product, Order, AmbulanceRequest, Document, HealthRecord
from .forms import AppointmentForm, AmbulanceForm, DocumentForm

def patient_only(user):
    return hasattr(user, "profile") and user.profile.role == "patient"

@login_required
def dashboard(request):
    if not patient_only(request.user):
        messages.error(request, "Access denied.")
        return redirect("main:home")
    return render(request, "patient/dashboard.html")

@login_required
def appointments(request):
    items = Appointment.objects.filter(patient=request.user)
    return render(request, "patient/appointments.html", {"items": items})

@login_required
def book_appointment(request):
    form = AppointmentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        appt = form.save(commit=False)
        appt.patient = request.user
        appt.save()
        messages.success(request, "Appointment booked successfully!")
        return redirect("patient:appointments")
    return render(request, "patient/appointment_form.html", {"form": form})

@login_required
def products(request):
    items = Product.objects.all()
    return render(request, "patient/products.html", {"items": items})

@login_required
def buy(request, pk):
    product = get_object_or_404(Product, pk=pk)
    Order.objects.create(patient=request.user, product=product, quantity=1, total=product.price)
    messages.success(request, f"Purchased {product.name} successfully!")
    return redirect("patient:orders")

@login_required
def orders(request):
    orders = Order.objects.filter(patient=request.user)
    return render(request, "patient/orders.html", {"orders": orders})

@login_required
def ambulance(request):
    form = AmbulanceForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        obj = form.save(commit=False)
        obj.patient = request.user
        obj.save()
        messages.success(request, "Ambulance request submitted.")
        return redirect("patient:ambulance")
    requests = AmbulanceRequest.objects.filter(patient=request.user)
    return render(request, "patient/ambulance.html", {"form": form, "requests": requests})

@login_required
def documents(request):
    form = DocumentForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        doc = form.save(commit=False)
        doc.patient = request.user
        doc.save()
        messages.success(request, "Document uploaded successfully!")
        return redirect("patient:documents")
    files = Document.objects.filter(patient=request.user)
    return render(request, "patient/documents.html", {"form": form, "files": files})

@login_required
def health(request):
    records = HealthRecord.objects.filter(patient=request.user)
    return render(request, "patient/health.html", {"records": records})
