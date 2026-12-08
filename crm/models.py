from django.db import models
from order_module.models import *

# Create your models here.

class CustomerTag(models.Model):
    name = models.CharField(max_length=100,verbose_name="نام تگ")
    class Meta:
        verbose_name = "تگ مشتری"
        verbose_name_plural = "تگ های مشتری"
    def __str__(self):
        return self.name

class CRMProfile(models.Model):
    customer = models.OneToOneField(Customer,on_delete=models.CASCADE,related_name="crm_profile",verbose_name="مشتزی ")
    tags = models.ManyToManyField(CustomerTag,blank=True,verbose_name="تگ ها")
    lifetime_value = models.PositiveIntegerField(default=0,verbose_name="ارزش کل خرید(تومان)")
    last_contact = models.DateTimeField(null=True,blank=True,verbose_name="آخرین تماس ")
    acquisition_source = models.CharField(max_length=100,verbose_name="منبع جذب")
    is_vip = models.BooleanField(default=False,verbose_name="آیا مشتری ویژه هست؟")

    class Meta:
        verbose_name = "پروفایل CRM"
        verbose_name_plural = "پروفایل های CRM"


    def __str__(self):
        return f"CRM پروفایل -{self.customer}"

    def lifetime_value_display(self):
        return f"{self.lifetime_value:,} تومان"

class CustomerNote(models.Model):
    crm_profile = models.ForeignKey(CRMProfile,on_delete=models.CASCADE,related_name='notes',verbose_name='پروفایل مشتری ')
    text = models.TextField(verbose_name="متن یادداشت")
    created_at = models.DateTimeField(auto_now_add=True,verbose_name="تاریخ ثبت")

    class Meta:
        verbose_name="یادداشت در مورد مشتری"
        verbose_name_plural="یادداشت ها در مورد مشتری"

    def __str__(self):
        return f"یادداشت-{self.crm_profile.customer}"
