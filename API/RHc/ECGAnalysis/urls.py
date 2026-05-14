
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path("", views.index),
    path("patients/add", views.register_patient),
    path("ecg/send", views.recvECG),
    path("patients/view/<str:patientID>/", views.view_patient),
    
]