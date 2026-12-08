
from django.db import models
from django.utils import timezone
from account_module.models import User
from django.conf import settings 




class Header(models.Model):
   title = models.CharField(max_length=400,verbose_name='عنوان')
   image = models.ImageField(upload_to='images/',verbose_name='عکس')
   advertisement = models.CharField(max_length=300,verbose_name='تبلیغ')
   is_active = models.BooleanField(default=True)
   date = models.DateTimeField(auto_now=True,verbose_name=" تاریخ ایجاد")


   def __str__(self):
       return self.title

   class Meta:
       verbose_name=' هدر '
       verbose_name_plural = 'هدرها'
       ordering = ['-date']