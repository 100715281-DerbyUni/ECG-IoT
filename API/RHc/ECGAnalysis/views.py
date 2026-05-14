from django.shortcuts import render, redirect
from django.http import HttpResponse

from .models import Patient, ECGs

import datetime

# Create your views here.
def index(req):
    # Dashboard - View patients cards

    print(req)
    
    print(f"all patients:")

    patients = Patient.objects.all()

    
    return render(req, "index.html", {"Patients": patients})


def view_patient(req, patientID:str):

    patient_obj = Patient.objects.get(name=patientID)

    patient_content = {
        "Patient": patient_obj,
        "ECGs": ECGs.objects.filter(patient=patient_obj)
        }

    print(f"Viewing: {patient_content}")
    
    return render(req, "patient_details.html", patient_content)


def recvECG(req):
    if req.method == "GET":
        if "name" in req.GET and "reading" in req.GET:
            print(f"Found name parameter: {req.GET}")  
        
            name = req.GET["name"]
            res = Patient.objects.get(name=name)
            if res:
                # Found valid patient
                print(res)
                patient = res
                reading = req.GET["reading"]

                ecg_reading = ECGs()
                ecg_reading.patient = patient
                ecg_reading.reading = int(reading)
                ecg_reading.timestamp = datetime.datetime.now()
                
                ecg_reading.save()
            else:
                print("Patient not known in system")
        else:
            print("Got request but no valid args")

    return HttpResponse()


def register_patient(req):
    if req.method == "POST":
        print(f"Receive: {req.POST}")
        obj = Patient()
        obj.name = req.POST.get("Name")
        obj.save()
        return redirect("")

    return render(req, "reg_patient.html")