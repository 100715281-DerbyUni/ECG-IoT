from django.db import models
# Create your models here.

class Patient(models.Model):
    name = models.CharField(primary_key=True, max_length=50)
    def __str__(self):
        return self.name
    
class ECGs(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    reading = models.IntegerField()
    timestamp = models.TimeField()