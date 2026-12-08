from django.db import models
from django.contrib.auth.models import AbstractUser


# Create your models here.

class User(AbstractUser):
    mobile = models.CharField(max_length=100,verbose_name='موبایل',null=True ,blank=True )
    email_active_code = models.CharField(max_length=300,verbose_name=   'کد فعالسازی ایمیل',null=True ,blank=True)
    avatar = models.ImageField(upload_to="images/avatar",null=True,blank=True,verbose_name="تصویر")
    address = models.TextField(null=True,blank=True,verbose_name="آدرس")

    def __str__(self):
        return str(self.username)

    class Meta:
        verbose_name = 'کاربر'
        verbose_name_plural = 'کاربران'