from django.shortcuts import render,redirect
from django.views.generic import View
from django.views.generic import ListView
from .models import *
from order_module.models import *
from django.urls import reverse 




# Create your views here.

class ProductListView(ListView):
    template_name= 'product_module/product_list.html'
    model = Product
    context_object_name = 'products'
    paginate_by = 6

    def get_queryset(self,**kwargs):
        category_slug = self.kwargs.get('category_slug')
        return Product.objects.filter(category__slug=category_slug,is_active=True).order_by('-published_date')

    def get_context_data(self,**kwargs):
        context = super(ProductListView,self).get_context_data(**kwargs)
        #if CartItem.cart.is_paid==True:


    
        return context
        # if self.request.user.is_authenticated:
        #     user = self.request.user
        #     customer, created = Customer.objects.get_or_create(user=user)
        #     cart = Cart.objects.filter(customer=customer, is_paid=False).first()
        #     context['user'] = user
        #     context['customer'] = customer
        #     context['cart'] = cart
        #     return context
        # else:
        #     context['user']= self.request
        #     context['customer']=None
        #     context['cart']=None
        #















