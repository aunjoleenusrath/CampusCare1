from django.contrib import admin
from .models import (
    PatientProfile,
    Appointment,
    Product,
    Order,
    AmbulanceRequest,
    HealthRecord,
    Document
)

@admin.register(PatientProfile)
class PatientProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'patient_type', 'age', 'blood_group', 'phone')
    search_fields = ('user__username', 'user__email', 'patient_type')

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'date', 'time', 'status')
    list_filter = ('status', 'date')
    search_fields = ('patient__username', 'doctor')

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price')
    list_filter = ('category',)
    search_fields = ('name',)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('patient', 'product', 'quantity', 'total', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('patient__username', 'product__name')

@admin.register(AmbulanceRequest)
class AmbulanceAdmin(admin.ModelAdmin):
    list_display = ('patient', 'location', 'emergency_type', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('patient__username', 'location')

@admin.register(HealthRecord)
class HealthRecordAdmin(admin.ModelAdmin):
    list_display = ('patient', 'heart_rate', 'blood_pressure', 'bmi', 'date')
    list_filter = ('date',)
    search_fields = ('patient__username',)

@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'title', 'uploaded_at')
    search_fields = ('patient__username', 'title')
