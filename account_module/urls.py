from django.urls import path
from . import views
from .views import *


app_name = "account_module"
urlpatterns=[

     path('register/',RegisterView.as_view(),name='register'),
     path('activate_account/<email_active_code>/',ActivateAccountView.as_view(),name='activate_account'),
     path('login/',LoginView.as_view(),name='login'),
     path('logout/',LogoutView.as_view(),name='logout'),



     path('forget_pass/',ForgetView.as_view(),name='forget_pass'),
     path('reset_pass/<active_code>',ResetView.as_view(),name='reset_pass'),













]
