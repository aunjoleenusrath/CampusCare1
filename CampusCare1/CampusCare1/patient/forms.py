from django import forms
from .models import Appointment, AmbulanceRequest, Document

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ["doctor", "date", "time", "symptoms"]
        widgets = {
            "doctor": forms.TextInput(attrs={"class": "form-control", "placeholder": "Doctor Name"}),
            "date": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "time": forms.TimeInput(attrs={"type": "time", "class": "form-control"}),
            "symptoms": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "Describe symptoms"}),
        }

class AmbulanceForm(forms.ModelForm):
    class Meta:
        model = AmbulanceRequest
        fields = ["location", "emergency_type"]
        widgets = {
            "location": forms.TextInput(attrs={"class": "form-control"}),
            "emergency_type": forms.TextInput(attrs={"class": "form-control"}),
        }

class DocumentForm(forms.ModelForm):
    class Meta:
        model = Document
        fields = ["title", "file"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "file": forms.FileInput(attrs={"class": "form-control"}),
        }
