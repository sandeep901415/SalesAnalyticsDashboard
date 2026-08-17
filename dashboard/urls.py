from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path("reports/", views.reports, name="reports"),
    path("reports/export/", views.export_sales_csv, name="export_sales_csv"),
    path("update/<int:pk>/", views.update_customer, name="update_customer"),
    path("delete/<int:pk>/", views.delete_customer, name="delete_customer"),
    path("sales/", views.sales, name="sales"),
    path("sale/update/<int:pk>/", views.update_sale, name="update_sale"),
    path("sale/delete/<int:pk>/", views.delete_sale, name="delete_sale"),
]