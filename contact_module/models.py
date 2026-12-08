from django.db import models

# Create your models here.
class ContactUs(models.Model):
    title = models.CharField(max_length=200,verbose_name="موضوع")
    name = models.CharField(max_length=300,verbose_name="نام و نام خانوادگی")
    email = models.EmailField(max_length=300,verbose_name="ایمیل")
    text = models.TextField(verbose_name="متن پیام")
    date_added = models.DateTimeField(auto_now_add=True,verbose_name="زمان ثبت")
    response = models.TextField(null=True,blank=True,verbose_name="متن پاسخ پیام")
    is_reade_by_admin = models.BooleanField(default=False, verbose_name="خوانده شده توسط ادمین؟")
    status = models.BooleanField(default=False,verbose_name="آیا نمایش داده شود؟")


    class Meta:
        verbose_name = "تماس با ما  "
        verbose_name_plural="لیست تماس با ما "
        ordering=['date_added']

    def __str__(self):
        return self.title

