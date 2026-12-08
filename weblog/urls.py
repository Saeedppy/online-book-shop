from django.urls import path 
from .views import * 

app_name="weblog"
urlpatterns=[
    path('',WeblogView.as_view(),name="weblog"),
    path('detail/<slug:slug>',ArticleDetailView.as_view(),name="article_detail"),

]