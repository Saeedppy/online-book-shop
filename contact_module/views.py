from django.shortcuts import render,redirect
from .forms import ContactUsModelsForm
from .models import ContactUs
from django.views import View


# Create your views here.



class ContactUsView(View):
    def get(self,request):
        contact_form = ContactUsModelsForm()
        contacts = ContactUs.objects.filter(status=True)
        context = {
            'contact_form': contact_form,
            'contacts': contacts,
        }
        return render(request,'contact_module/contact_us_page.html',context)

    def post(self,request):
        contact_form = ContactUsModelsForm(request.POST)
        if contact_form.is_valid():
            contact_form.save()
            # اینجا میتونم یه مسیج موفقیت بذارم
            return redirect('blog:home')
        context={
            'contact_form':contact_form
        }
        return render(request, 'contact_module/contact_us_page.html',context)









#def contact_us_page(request):
 #   if request.method == 'POST':
  #      contact_form = ContactUsModelsForm(request.POST)
 #       if contact_form.is_valid():
 ##           contact_form.save()
 #           return redirect('blog:home')


   # else:
    #    contact_form = ContactUsModelsForm()

   # context={
    #    'contact_form':contact_form,
   # }
    #return render(request,'contact_module/contact_us_page.html',context)
