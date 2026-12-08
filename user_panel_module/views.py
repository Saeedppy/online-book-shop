from django.shortcuts import render
from django.views.generic import TemplateView 
from django.views import View
from .forms import *
from account_module.models import User

# Create your views here.


class UserPanelModulePage(TemplateView):
    template_name="user_panel_module/user_panel_module_page.html"


def user_panel_menu(request):
    return render(request,'user_panel_module/includes/user_panel_menu.html')






class EditProfileUserView(View):
    def get(self,request):
        current_user = User.objects.filter(id=request.user.id).first()
        edit_form = EditProfileModelForm(instance=current_user)
        context={
            'form':edit_form,
        }
        return render(request,'user_panel_module/edit-profile-user.html',context)

    def post(self,request):
        current_user = User.objects.filter(id=request.user.id).first()
        edit_form = EditProfileModelForm(request.POST,request.FILES,instance=current_user)
        if edit_form.is_valid():
            edit_form.save()
     
      
        context={
            'form': edit_form,
        }
        return render(request,'user_panel_module/edit-profile-user.html',context)


class ChangePasswordView(View):
    def get(self,request):
        current_user = User.objects.filter(id=request.user.id).first()
        form = ChangePasswordForm()
        context={
            'form': form,
        }
        return render(request,'user_panel_module/change-password.html',context)
    def post(self,request):
        current_user = User.objects.filter(id=request.user.id).first()
        form = ChangePasswordForm(request.POST)
        if form.is_valid():
            password = form.cleaned_data.get('current_password')
            current_password = current_user.check_password(password)
            if current_password :
                new_password = form.cleaned_data.get('new_password')
                current_user.set_password(new_password)
                current_user.save()

        context={
            'form': form ,
            'current_user': current_user,
        }
        return render(request,'user_panel_module/change-password.html',context)








