from django.shortcuts import render
from .models import Customer

def home(request):
    customers = Customer.objects.all()
    
    return render(request, "dashboard/home.html", {"customers": customers})