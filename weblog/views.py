from django.shortcuts import render
from django.views import View 
from .models import * 
from django.views.generic import DetailView 



# Create your views here.


class WeblogView(View):
    def get(self,request):
        articles = Article.objects.filter(status=True)
        
        context={
            'articles': articles,
        }
        return render(request,'weblog/weblog.html',context)
    def post(self,request):
        pass 


class ArticleDetailView(DetailView):
    model= Article 
    template_name="weblog/detail.html"
    context_object_name="article"
