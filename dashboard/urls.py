from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path("update/<int:pk>/", views.update_customer, name="update_customer"),
    path("delete/<int:pk>/", views.delete_customer, name="delete_customer"),
]