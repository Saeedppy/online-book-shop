from django.contrib import admin
from django.urls import path
from . import views


app_name="contact_module"
urlpatterns=[
    #path('',views.contact_us_page,name='contact-us')
    path('',views.ContactUsView.as_view(),name='contact-us')
]