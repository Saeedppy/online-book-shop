from django.contrib import admin
from .models import *
from product_module.models import *
# Register your models here.


admin.site.register(Category)
admin.site.register(Product)
