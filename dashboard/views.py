from django.shortcuts import render, redirect, get_object_or_404
import csv
from django.http import HttpResponse
from django.contrib import messages
from django.db.models import Sum, Count
from django.db.models.functions import ExtractMonth

from .models import Customer, Sale
from .forms import CustomerForm, SaleForm
from django.core.paginator import Paginator


def home(request):
    search = request.GET.get("search")
    if search:
        customers = Customer.objects.filter(name__icontains=search)
    else:
        sort = request.GET.get("sort")
        customers = Customer.objects.all()
        if sort == "az":
            customers = customers.order_by("name")

        elif sort == "za":
            customers = customers.order_by("-name")

    total_customers = customers.count()
    total_revenue = Sale.objects.aggregate(Sum("amount"))["amount__sum"] or 0
    total_sales = Sale.objects.count()


    product_totals = (
        Sale.objects
        .values("product")
        .annotate(total=Count("id"))
        .order_by("-total")
    )

    monthly_sales = (
        Sale.objects
        .annotate(month=ExtractMonth("date"))
        .values("month")
        .annotate(total=Sum("amount"))
        .order_by("month")
    )

    months = []
    totals = []

    month_names = ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec" ]

    for sale in monthly_sales:
        months.append(month_names[sale["month"]])
        totals.append(float(sale["total"]))

    product_sales = (
        Sale.objects
        .values("product")
        .annotate(total=Sum("amount"))
        .order_by("-total")
    )

    products = []
    product_totals = []

    for sale in product_sales:
        products.append(sale["product"])
        product_totals.append(float(sale["total"]))

    paginator = Paginator(customers, 5)
    page_number = request.GET.get("page")
    customers = paginator.get_page(page_number)

    if request.method == "POST":
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Customer Added Successfully!")
            return redirect("home")
    else:
        form = CustomerForm()

    
    return render(request, "dashboard/home.html", {"customers": customers, 
                                                   "form": form, 
                                                   "total_customers": total_customers, 
                                                   "total_revenue": total_revenue, 
                                                   "total_sales": total_sales, 
                                                   "months": months,
                                                   "totals": totals,
                                                   "products": products,
                                                   "product_totals": product_totals,
                                                   })

def reports(request):
    sales = Sale.objects.all().order_by("-date")

    search = request.GET.get("search")

    if search:
        sales = sales.filter(
            product__icontains=search
        ) | sales.filter(
            customer__name__icontains=search
        )

    paginator = Paginator(sales, 5)
    page_number = request.GET.get("page")
    sales = paginator.get_page(page_number)

    total_sales = Sale.objects.count()
    total_revenue = Sale.objects.aggregate(
        Sum("amount")
    )["amount__sum"] or 0

    return render(request, "dashboard/reports.html", {
        "sales": sales,
        "total_sales": total_sales,
        "total_revenue": total_revenue,
        "search": search,
    })

def export_sales_csv(request):
    sales = Sale.objects.all().order_by("-date")

    search = request.GET.get("search")

    if search:
        sales = sales.filter(
            product__icontains=search
        ) | sales.filter(
            customer__name__icontains=search
        )

    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="sales_report.csv"'

    writer = csv.writer(response)

    writer.writerow([
        "Customer",
        "Product",
        "Amount",
        "Date"
    ])

    for sale in sales:
        writer.writerow([
            sale.customer.name,
            sale.product,
            sale.amount,
            sale.date
        ])

    return response

def update_customer(request, pk):
    customer = get_object_or_404(Customer, id=pk)
    if request.method == "POST":
        form = CustomerForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            messages.success(request, "Customer Updated Successfully!")
            return redirect("home")
    else:
        form = CustomerForm(instance=customer)
    customers = Customer.objects.all()
    total_customers = customers.count()
    return render(request, "dashboard/home.html", { "customers": customers, "form":form})

def delete_customer(request, pk):
    customer = get_object_or_404(Customer, id=pk)
    customer.delete()
    messages.success(request, "Customer Deleted Successfully!")
    return redirect("home")

def update_sale(request, pk):
    sale = get_object_or_404(Sale, id=pk)

    if request.method == "POST":
        form = SaleForm(request.POST, instance=sale)
        if form.is_valid():
            form.save()
            messages.success(request, "Sale Updated Successfully!")
            return redirect("sales")
    else:
        form = SaleForm(instance=sale)

    sales = Sale.objects.all()

    return render(request, "dashboard/sales.html", {
        "sales": sales,
        "form": form,
    })


def delete_sale(request, pk):
    sale = get_object_or_404(Sale, id=pk)
    sale.delete()
    messages.success(request, "Sale Deleted Successfully!")
    return redirect("sales")

def sales(request):
    sales = Sale.objects.all()

    search = request.GET.get("search")

    if search:
        sales = sales.filter(
          product__icontains=search  
        ) | sales.filter(
            customer__name__icontains=search
        )

    if request.method == "POST":
        form = SaleForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Sale Added Successfully!")
            return redirect("sales")
    else:
        form = SaleForm()

    return render(request, "dashboard/sales.html", {
        "sales": sales,
        "form": form,
    })