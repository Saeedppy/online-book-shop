from django.urls import path
from .views import *



app_name="product_module"
urlpatterns = [
    path('category/<slug:category_slug>',ProductListView.as_view(),name='product_list'),

]