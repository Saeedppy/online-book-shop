from django.urls import path
from . import views
from .views import *


app_name='crm'
urlpatterns = [
    path('dashboard/',views.dashboard,name='dashboard'),
    path('customers/',views.customer_list,name='customer_list'),
    path('customers/<int:pk>/',CustomerDetailView.as_view(),name='customer_detail'),
]


