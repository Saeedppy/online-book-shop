from django.contrib.auth import login,logout
from django.shortcuts import render, redirect
from django.urls import reverse
from django.utils.crypto import get_random_string
from django.views.generic import View
from .forms import *
from .models import User
from django.http import Http404
from utils.email_service import send_email

#
# # Create your views here.



class RegisterView(View):
    def get(self,request):
        register_form = RegisterForm()
        context={
            'register_form':register_form,
        }
        return render(request,'account_module/register.html',context)
    def post(self,request):
        register_form = RegisterForm(request.POST)
        if register_form.is_valid():
            user_email = register_form.cleaned_data.get('email')
            user_pass = register_form.cleaned_data.get('password')
            user:User = User.objects.filter(email__iexact=user_email).exists()
            if user:
                register_form.add_error('email','ایمیل وارد شده تکراری است ')
            else:
                new_user=User(
                    email=user_email,
                    username=user_email,
                    is_active=False,
                    email_active_code=get_random_string(72)
                )
                new_user.set_password(user_pass)
                new_user.save()
                #send email active code
                send_email(  'فعالسازی حساب کاربری' , new_user.email,{'user':new_user},'emails/activate_account.html')
                return redirect(reverse('account_module:login'))
        context={
            'register_form':register_form,
        }
        return render(request,'account_module/register.html',context)


class ActivateAccountView(View):
    def get(self,request,email_active_code):
        user:User=User.objects.filter(email_active_code__iexact=email_active_code).first()
        if user is not None:
            if not user.is_active:
                user.is_active = True
                user.email_active_code = get_random_string(72)
                user.save()
                return redirect(reverse('account_module:login'))
            else:
                pass
                #send error for karbar
        else:
            raise Http404


class LoginView(View):
    def get(self,request):
        login_form = LoginForm()
        context={
            'login_form':login_form,
        }
        return render(request,'account_module/login.html',context)
    def post(self,request):
        login_form = LoginForm(request.POST)
        if login_form.is_valid():
            user_email = login_form.cleaned_data.get('email')
            user_pass = login_form.cleaned_data.get('password')
            user: User = User.objects.filter(email__iexact=user_email).first()
            if user is not None:
                is_correct_password = user.check_password(user_pass)
                if is_correct_password :
                    login(request,user)
                    return redirect(reverse('blog:home'))
                else:
                    login_form.add_error('password','رمز عبور اشتباه است')
            else:
                login_form.add_error('email','ایمیل وارد شده وجود ندارد ')
        context={
            'login_form':login_form,
        }
        return render(request,'account_module/login.html',context)



class ForgetView(View):
    def get(self,request):
        forget_form = ForgetForm()
        context={
            'forget_form':forget_form
        }
        return render(request,'account_module/forget.html',context)
    def post(self,request):
        forget_form = ForgetForm(request.POST)
        if forget_form.is_valid():
            user_email = forget_form.cleaned_data.get('email')
            user: User = User.objects.filter(email__iexact=user_email).first()
            if user is not None:
                send_email(  'بازیابی رمز عبور' , user.email,{'user':user},'emails/forget.html')
                forget_form.add_error('email','وارد حساب ایمیل خود شوید و لینک تغییر رمز عبور را کلیک کنید')
            else:
                forget_form.add_error('email','این کاربر وجود ندارد')
        context={
            'forget_form':forget_form,
        }
        return render(request,'account_module/forget.html',context)



class ResetView(View):
    def get(self,request,active_code):
        user: User= User.objects.filter(email_active_code__iexact=active_code).first()
        if user is None:
            raise Http404
        else:
            reset_form = ResetForm()
        context={
            'reset_form':reset_form,
            'user':user,
        }
        return render(request,'account_module/reset.html',context)
    def post(self,request,active_code):
        reset_form = ResetForm(request.POST)
        if reset_form.is_valid():
            user_pass = reset_form.cleaned_data.get('password')
            user: User = User.objects.filter(email_active_code__iexact=active_code).first()
            if user is None:
                return redirect(reverse('account_module:login'))
            else:
                user.set_password(user_pass)
                user.is_active=True
                user.email_active_code=get_random_string(72)
                user.save()
                return redirect(reverse('blog:home'))
        context={
            'reset_form':reset_form,
            'user':user,
        }
        return render(request,'account_module/reset.html',context)


class LogoutView(View):
    def get(self,request):
        logout(request)
        return redirect(reverse('account_module:login'))