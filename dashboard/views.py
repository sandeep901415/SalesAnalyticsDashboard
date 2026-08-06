from django.shortcuts import render, redirect, get_object_or_404
from .models import Customer
from .forms import CustomerForm

def home(request):
    customers = Customer.objects.all()

    if request.method == "POST":
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = CustomerForm()

    
    return render(request, "dashboard/home.html", {"customers": customers, "form": form,})

def update_customer(request, pk):
    customer = get_object_or_404(Customer, id=pk)
    if request.method == "POST":
        form = CustomerForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = CustomerForm(instance=customer)
    customers = Customer.objects.all()
    return render(request, "dashboard/home.html", { "customers": customers, "form":form})

def delete_customer(request, pk):
    customer = get_object_or_404(Customer, id=pk)
    customer.delete()
    return redirect("home")