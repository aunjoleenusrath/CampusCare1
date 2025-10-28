from django.db import models
from django.contrib.auth.models import User

class PatientProfile(models.Model):
    ROLE_CHOICES = [('student', 'Student'), ('teacher', 'Teacher')]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="patient_profile")
    patient_type = models.CharField(max_length=20, choices=ROLE_CHOICES)
    age = models.PositiveIntegerField(null=True, blank=True)
    blood_group = models.CharField(max_length=5, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    address = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return f"{self.user.username} ({self.patient_type})"


class Appointment(models.Model):
    STATUS = [('pending', 'Pending'), ('confirmed', 'Confirmed'), ('completed', 'Completed')]
    patient = models.ForeignKey(User, on_delete=models.CASCADE)
    doctor = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()
    symptoms = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS, default='pending')

    def __str__(self):
        return f"{self.patient.username} - {self.doctor}"


class Product(models.Model):
    CATEGORY = [('medicine', 'Medicine'), ('equipment', 'Equipment')]
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50, choices=CATEGORY)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='products/', blank=True)

    def __str__(self):
        return self.name


class Order(models.Model):
    patient = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    total = models.DecimalField(max_digits=8, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order by {self.patient.username}"


class AmbulanceRequest(models.Model):
    patient = models.ForeignKey(User, on_delete=models.CASCADE)
    location = models.CharField(max_length=200)
    emergency_type = models.CharField(max_length=200)
    status = models.CharField(max_length=20, default="Pending")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Ambulance Request ({self.patient.username})"


class HealthRecord(models.Model):
    patient = models.ForeignKey(User, on_delete=models.CASCADE)
    heart_rate = models.IntegerField()
    blood_pressure = models.CharField(max_length=10)
    bmi = models.FloatField()
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"HealthRecord ({self.patient.username})"


class Document(models.Model):
    patient = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to='documents/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.patient.username})"
