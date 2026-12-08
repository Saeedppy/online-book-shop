
from django import forms
from .models import ContactUs


class ContactUsModelsForm(forms.ModelForm):
    class Meta:
        model = ContactUs
        fields = ['name','email','title','text',]










