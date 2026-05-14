from django.contrib import admin
from .models import Patient, ECGs


admin.site.register([Patient, ECGs])