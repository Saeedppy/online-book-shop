from django.urls import path
from .views import *
from . import views 


app_name="order_module"
urlpatterns = [
    path('add-to-cart/', AddToCartView.as_view(), name='add-to-cart'),
    path('cart_snipped/', CartSnippedView.as_view(), name='cart_snipped'),
    path('remove-from-cart/',RemoveFromCartView.as_view(),name="remove-from-cart"),
    path('order_detail/',OrderView.as_view(),name="order"),
    path('check-and-get-book/<slug:product_slug>/', CheckBookDownloadView.as_view(), name='check_and_get_book'),
    path('pdf/<slug:product_slug>/', PdfBookDownloadView.as_view(), name='pdf_book'),


    path('request-payment/', views.request_payment, name='request_payment'),
    path('verify-payment/', views.verify_payment, name='verify_payment'),

]
   
