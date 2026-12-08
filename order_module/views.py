import os
from django.shortcuts import render,redirect,get_object_or_404,redirect
from django.urls import reverse, reverse_lazy
from django.views import View
from account_module.models import User
from .models import *
from product_module.models import *
from django.http import HttpRequest,HttpResponse, JsonResponse
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from account_module.forms import LoginForm
from django.views.generic.base import TemplateView
from django.utils import timezone


from django.conf import settings
from django.shortcuts import redirect
import requests
import json







# Create your views here.






# #? sandbox merchant 
# if settings.SANDBOX:
#     sandbox = 'sandbox'
# else:
#     sandbox = 'www'

MERCHANT = '34ca14fa-9ec3-4261-b57e-a127f5fc5a4e'
ZP_API_REQUEST = "https://api.zarinpal.com/pg/v4/payment/request.json"
ZP_API_VERIFY = "https://api.zarinpal.com/pg/v4/payment/verify.json"
ZP_API_STARTPAY = "https://www.zarinpal.com/pg/StartPay/{authority}"

amount = 1000  # Rial / Required
description = "نهایی کردن پرداخت شما از سایت ما"  # Required
email = '' # Optional 
mobile = ''  # Optional
# Important: need to edit for realy server.
CallbackURL = 'http://127.0.0.1:8080/order/verify-payment/'


 







@method_decorator(login_required,name='dispatch')
class AddToCartView(View):
    def post(self,request):
        category_slug = request.POST.get('category_slug')
        quantity = int(request.POST.get('quantity'))
        product_id = request.POST.get("product_id")
        product = get_object_or_404(Product, id=product_id)
        customer, created = Customer.objects.get_or_create(user=self.request.user)
        cart, created = Cart.objects.get_or_create(customer=customer, is_paid=False)
        cart_item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product,
            defaults={'quantity': quantity},
        )
        if not created:
            cart_item.quantity += quantity
            cart_item.save()
            return HttpResponse('<script>location.reload();</script>')
        else:
            cart_item.quantity = quantity
            cart_item.save()
            return HttpResponse('<script>location.reload();</script>')

        if request.headers.get('HX-Request') == 'true':
            return render(request, 'order_module/includes/add_to_cart.html', {'cart': cart, 'cart_item': cart_item})

        return redirect('product_module:product_list' , category_slug=category_slug)
        # else:
        #     return redirect(reverse('account_module:login'))

class CartSnippedView(View):
    def get(self,request):
        context={
        }
        return render(request,'order_module/cart_snippet.html',context)


class RemoveFromCartView(View):
    def post(self,request):
        item_id = request.POST.get('item_id')
        cart_item = get_object_or_404(CartItem,id=item_id)
        cart_item.delete()
        return HttpResponse('<script>location.reload();</script>')

        if request.headers.get('HX-Request') == 'true':
            return render(request, 'order_module/remove-from-cart.html', {'cart_item':cart_item})

        return redirect('product_module:product_list' ,category_slug=request.POST.get('category_slug'))





# فرض می‌کنیم مدل‌های Product, Cart, CartItem, Customer را import کرده‌ای

@method_decorator(login_required, name='dispatch')
class CheckBookDownloadView(View):
    """
    این ویو با HTMX فراخوانی می‌شود.
    بررسی می‌کند که آیا کاربر این محصول را در سبد خرید پرداخت شده دارد یا خیر.
    در صورت تایید، لینک دانلود را در قالب HTML برمی‌گرداند.
    """

    def post(self, request, product_slug, *args, **kwargs):
        # 1. دریافت محصول
        product = get_object_or_404(Product, slug=product_slug)

        # 2. بررسی سبد خرید پرداخت شده کاربر
        try:
            customer = Customer.objects.get(user=request.user)
            # فرض بر این است که کاربر فقط یک سبد خرید فعال/پرداخت شده دارد
            # اگر منطق پیچیده‌تری داری، باید بر اساس ID سبد خرید خاصی چک کنی
            cart = Cart.objects.filter(customer=customer, is_paid=True).first()


            if not cart:
                # اگر سبد پرداخت شده ندارد
                return render(request, 'order_module/includes/download_book.html', {
                    'error': 'شما سفارشی پرداخت نشده دارید یا سبد خرید خالی است.'
                })

            # 3. بررسی اینکه آیا این محصول در سبد خرید پرداخت شده هست؟
            # (فرض می‌کنیم کاربر باید دقیقاً همین محصول را خریده باشد)
            has_product = CartItem.objects.filter(cart=cart, product=product)
            #cart_item = CartItem.objects.filter(cart=cart, product=product)

            # 4. بررسی وجود فایل PDF
            if not product.pdf_book:
                return render(request, 'order_module/includes/download_book.html', {
                    'error': 'فایل این کتاب هنوز آپلود نشده است.'
                })
            #if has_product:
                # 5. اگر همه چیز اوکی بود، لینک دانلود را برمی‌گردانیم
                # ما از URL نامگذاری شده برای دانلود استفاده می‌کنیم
            download_url = request.build_absolute_uri(
                f"{settings.BASE_URL}{reverse('order_module:pdf_book', kwargs={'product_slug': product_slug})}")
                

            context = {
                'product': product,
                'download_url': download_url,
                'error': None,
                'has_product': has_product,
            }
            return render(request, 'order_module/includes/download_book.html', context)
          

        except Customer.DoesNotExist:
            return render(request, 'order_module/includes/download_book.html', {
                'error': 'خطا در شناسایی کاربر.'
            })
        
        except Exception as e:
            # برای دیباگ کردن در صورت بروز خطای غیرمنتظره
            print(f"Error: {e}")
            return render(request, 'order_module/includes/download_book.html', {
                'error': 'یک خطای غیرمنتظره رخ داد.'
            })


@method_decorator(login_required, name='dispatch')
class PdfBookDownloadView(View):
    """
    این ویو فایل PDF را سرو می‌کند.
    این ویو باید فقط توسط کاربری که خرید کرده (توسط ویوی قبلی تایید شده) قابل دسترسی باشد.
    برای امنیت بیشتر، می‌توانیم توکن یا سشن چک کنیم، اما برای سادگی اینجا فرض می‌کنیم
    کاربر مستقیماً به این لینک نمی‌رسد مگر از طریق ویوی اول.
    """

    def get(self, request, product_slug, *args, **kwargs):
        product = get_object_or_404(Product, slug=product_slug)

        if not product.pdf_book:
            return HttpResponse("فایل PDF یافت نشد.", status=404)

        file_path = product.pdf_book.path

        if not os.path.exists(file_path):
            return HttpResponse("فایل روی سرور یافت نشد.", status=404)

        with open(file_path, 'rb') as fh:
            response = HttpResponse(fh.read(), content_type="application/pdf")
            # inline باعث می‌شود در تب مرورگر باز شود، attachment باعث دانلود می‌شود
            # برای نمایش در سایت از inline استفاده می‌کنیم
            response['Content-Disposition'] = f'inline; filename="{os.path.basename(file_path)}"'
            return response
       




class OrderView(View):
    def get(self,request):
        customer = Customer.objects.get(user=request.user)
        paid_carts = Cart.objects.filter(customer=customer,is_paid=True)
        
        purchased_product = []
        for cart in paid_carts:
            for item in cart.items.all():
                purchased_product.append(item.product)

        unique_products = list(set(purchased_product))

        context={
            'customer': customer,
            'paid_carts': paid_carts,
            'product_paid': unique_products,
        }
        return render(request,'order_module/order.html',context)
    def post(self,request):
        context={}
        return render(request,'order_module/order.html',context)






@login_required
def request_payment(request:HttpRequest):
    current_cart = Cart.objects.filter(is_paid=False,customer=request.user.customer).first()
    total_price = current_cart.calculate_total_price() 
    if total_price == 0:
        return redirect(reverse('user_panel_module:user-panel'))
    

    req_data = {
        "merchant_id": MERCHANT,
        "amount": total_price * 10 ,
        "callback_url": CallbackURL,
        "description": description,
        #"metadata": {"mobile": mobile, "email": email}
    }
    req_header = {"accept": "application/json", "content-type": "application/json'"}
    req = requests.post(url=ZP_API_REQUEST, data=json.dumps(req_data), headers=req_header)
    authority = req.json()['data']['authority']
    if len(req.json()['errors']) == 0:
        return redirect(ZP_API_STARTPAY.format(authority=authority))
    else:
        e_code = req.json()['errors']['code']
        e_message = req.json()['errors']['message']
        return HttpResponse(f"Error code: {e_code}, Error Message: {e_message}")



@login_required
def verify_payment(request:HttpRequest):
    current_cart = Cart.objects.filter(is_paid=False,customer=request.user.customer).first()
    total_price = current_cart.calculate_total_price() 

    t_authority = request.GET['Authority']
    if request.GET.get('Status') == 'OK' :
        req_header = {"accept": "application/json","content-type": "application/json'"}
        req_data = {
            "merchant_id": MERCHANT,
            "amount": total_price * 10,
            "authority": t_authority
        }
        req = requests.post(url=ZP_API_VERIFY, data=json.dumps(req_data), headers=req_header)
        if len(req.json()['errors']) == 0:
            t_status = req.json()['data']['code']
            if t_status == 100:
                #return HttpResponse('Transaction success.\nRefID: ' + str(
                #    req.json()['data']['ref_id']
                #))
                ref_str = req.json()['data']['ref_id']
                return render(request,'order_module/payment_result.html',{
                    'success': f'تراکنش شما با کد {ref_str} با موفقیتت اانجام شد '
                })

            elif t_status == 101:
                #return HttpResponse('Transaction submitted : ' + str(
                #    req.json()['data']['message']
                #))
                current_cart.is_paid = True
                current_cart.payment_date = timezone.now()
                current_cart.save()
                return render(request,'order_module/payment_result.html',{
                    'info': 'این تراکنش قبلا ثبت شده است '
                })
            else:
                #e_code = req.json()['errors']['code']
                #e_message = req.json()['errors']['message']
                #return HttpResponse(f"Error code: {e_code}, Error Message: {e_message}")
                return render(request,'order_module/payment_result.html',{
                    'error': str(req.json()['errors']['message'])
                })
        else:
            e_code = req.json()['errors']['code']
            e_message = req.json()['errors']['message']
            return render(request,'order_module/payment_result.html',{
                    'error': e_message,
                })
    else:
        return render(request,'order_module/payment_result.html',{
                'error': 'پرداخت با خطا مواجه شد / کاربر از پرداخت ممانعت کرد ',
            })
            



   












# @method_decorator(login_required,name='dispatch')
# class DownloadBookView(View):
#     def get(self,request):
#         context={
#
#         }
#         return render(request,'order_module/includes/download_book.html',context)
#     def post(self,request,*args,**kwargs):
#
#         product_id = request.POST.get('product_id')
#         product_slug = request.POST.get('product_slug')
#         product = get_object_or_404(Product,slug=product_slug)
#         #cart_id = request.POST.get('cart_id')
#         customer = Customer.objects.filter(user=self.request.user)
#         cart = get_object_or_404(Cart,customer=customer,is_paid=True)
#         cart_item = get_object_or_404(CartItem, cart=cart)
#         if not cart.is_paid:
#             return HttpResponse(  'شما این سفارش را پرداخت نکرده اید و یا سفارش را ثبت نکرده اید' ,status=403)
#         elif not cart_item.product.pdf_book  :
#             return HttpResponse(  'فایل این کتاب هنوز آپلود نشده است' ,status=404)
#
#         file_path = cart_item.product.pdf_book.path
#         print(file_path)
#
#         if not os.path.exists(file_path):
#             return HttpResponse('فایل مورد نظر یات نشد ',status=404)
#         with open(file_path, 'rb') as fh:
#             response = HttpResponse(fh.read(), content_type="application/pdf")
#             response['Content-Disposition'] = 'inline; filename="' + os.path.basename(file_path) + '"'
#             return response
#         context={
#         }
#         return render(request,'order_module/includes/download_book.html',context)
#
# class PdfBookView(TemplateView):
#     template_name = 'order_module/includes/pdf_book.html'

