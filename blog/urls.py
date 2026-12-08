from django.urls import path
from .views import *


app_name = "blog"
urlpatterns=[

    path('',HomePageListView.as_view(),name='home'),
    path('about-us/',AboutUsView.as_view(),name='about-us'),
    path('store/',StoreView.as_view(),name='store'),
    path('blog/',BlogView.as_view(),name='blog'),
    path('success/',SuccessView.as_view(),name='success'),
    path('single-product/',SingleProductView.as_view(),name='single-product'),
    path('search_result/',SearchNavbarView.as_view(),name='search_result'),


    #path('category/<slug:category_slug>/',ProductListView.as_view(),name='product_list'),
    #path('detail/<slug:slug>',BookDetailView.as_view(),name='book_detail'),
    # path('articole/create/',ArticoleCreateView.as_view(),name='articole_create'),
    # path('articole/update/<int:pk>',ArticoleUpdateView.as_view(),name='articole_update'),
    # path('articole/delete/<int:pk>',ArticoleDeleteView.as_view(),name='articole_delete'),

    #path('remove-from-cart/',RemoveFromCartView.as_view(),name='remove-from-cart'),
]