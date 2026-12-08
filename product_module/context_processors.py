#from django.shortcuts import get_object_or_404
from .models import *
from django.core.paginator import Paginator 



def category_context(request):
    
    category_context = Category.objects.filter(is_active=True)
    paginator = Paginator(category_context,6)
    page = request.GET.get('page')
    categories = paginator.get_page(page)


    return {
        'category_context': category_context,
        'categories': categories,
    }







