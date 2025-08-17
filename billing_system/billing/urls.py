from django.urls import path
from . import views

urlpatterns = [
    path('', views.billing_form, name='billing_form'),
    path('generate/', views.generate_bill, name='generate_bill'),
    # path('bill/<int:pk>/', views.bill_success, name='bill_success'),
    path('history/', views.purchase_history, name='purchase_history'),
    path('purchase/<int:pk>/', views.purchase_detail, name='purchase_detail'),
]
