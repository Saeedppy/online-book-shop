from django.shortcuts import get_object_or_404
from .models import *



def cart_processor(request):
    try:
        if request.user.is_authenticated:
            customer_context = Customer.objects.get(user=request.user)
            cart_context = Cart.objects.filter(customer=customer_context, is_paid=False).first()
            items_context = CartItem.objects.filter(cart=cart_context)
            return {
                'cart_context': cart_context,
                'items_context': items_context,
            }
        else:
            return {
                'cart_context': '',
                'items_context': '',
            }

    except Cart.DoesNotExist:
        cart_context = None
        return {'cart_context': cart_context}






    #
    # if request.user.is_authenticated:
    #     customer_context = Customer.objects.filter(user=request.user)
    #     cart_context = Cart.objects.filter(customer=customer_context, is_paid=False)
    #
    # def my_context_processor(request):
    #     try:
    #         data = MyModel.objects.get(is_active=True)  # فقط یک مورد برمی‌گرداند
    #     except MyModel.DoesNotExist:
    #         data = None
    #
    #     return {'my_data': data}
    #
    #
    # else:
    #     return {
    #         'customer_context': '',
    #         'cart_context': '',
    #     }




